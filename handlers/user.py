import logging
from aiogram import types, Dispatcher
from config import ADMIN_ID
from database.db import add_user
from services.downloader import download_media
from services.sender import send_downloaded_file
from utils.validators import is_supported_url
from utils.messages import start_text, unsupported_text
from utils.helpers import safe_delete_message

logger = logging.getLogger(__name__)

async def start_cmd(message: types.Message):
    """
    Handles the /start command.
    """
    try:
        add_user(message.from_user.id)
        await message.answer(start_text())
    except Exception as e:
        logger.error(f"Start handler failed for user {message.from_user.id}: {e}")

async def text_handler(message: types.Message):
    """
    Handles incoming text messages, specifically URLs for downloading.
    """
    try:
        user_id = message.from_user.id
        add_user(user_id)
        
        text = (message.text or '').strip()
        if not text:
            return

        if is_supported_url(text):
            status_msg = await message.reply('⏳ <b>Downloading...</b> Please wait.', parse_mode='HTML')
            try:
                # Download the media
                result = await download_media(text)
                
                # Delete downloading status and show uploading status
                await safe_delete_message(message.bot, message.chat.id, status_msg.message_id)
                uploading_msg = await message.reply('📤 <b>Uploading...</b> Almost there.', parse_mode='HTML')
                
                # Send the file
                success = await send_downloaded_file(message.bot, message.chat.id, result)
                
                # Delete uploading status
                await safe_delete_message(message.bot, message.chat.id, uploading_msg.message_id)
                
                if not success:
                    await message.reply('❌ <b>Failed to send the file.</b> It might be too large for Telegram.', parse_mode='HTML')
                    
            except Exception as e:
                logger.error(f"Download pipeline failed for URL {text}: {e}")
                await safe_delete_message(message.bot, message.chat.id, status_msg.message_id)
                await message.reply(f'❌ <b>Error:</b> {str(e)}', parse_mode='HTML')
        else:
            # If not a supported URL, send the unsupported message
            if text.startswith('http'):
                await message.reply(unsupported_text(), parse_mode='HTML')
            else:
                await message.reply("👋 Send me a video link from supported platforms to download it!", parse_mode='HTML')
                
    except Exception as e:
        logger.error(f"Text handler failed: {e}")
        try:
            await message.reply('❌ <b>An unexpected error occurred.</b> Please try again later.', parse_mode='HTML')
        except Exception:
            pass

def register_user_handlers(dp: Dispatcher):
    dp.register_message_handler(start_cmd, commands=['start'])
    dp.register_message_handler(text_handler, content_types=types.ContentTypes.TEXT)
