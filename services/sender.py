import os
import shutil
import logging
from aiogram import types
from config import MAX_SEND_SIZE

logger = logging.getLogger(__name__)

async def send_downloaded_file(bot, chat_id, result):
    """
    Sends the downloaded file to the user and ensures cleanup.
    """
    filepath = result.get('filepath')
    temp_dir = result.get('temp_dir')
    title = result.get('title', 'video')
    
    if not filepath or not os.path.exists(filepath):
        logger.error(f"File not found for sending: {filepath}")
        return False

    try:
        size = os.path.getsize(filepath)
        caption = f"✅ <b>{title}</b>"
        
        # Try sending as video first if within size limits
        if size <= MAX_SEND_SIZE:
            try:
                with open(filepath, 'rb') as video:
                    await bot.send_video(chat_id, video, caption=caption, supports_streaming=True)
                return True
            except Exception as e:
                logger.warning(f"Failed to send as video, trying as document: {e}")
                with open(filepath, 'rb') as doc:
                    await bot.send_document(chat_id, doc, caption=caption)
                return True
        else:
            # Send as document if too large for video or exceeds limit
            with open(filepath, 'rb') as doc:
                await bot.send_document(chat_id, doc, caption=caption)
            return True
            
    except Exception as e:
        logger.error(f"Failed to send file to {chat_id}: {e}")
        await bot.send_message(chat_id, "❌ Failed to send the file. It might be too large or corrupted.")
        return False
    finally:
        # Always cleanup the temporary directory
        if temp_dir and os.path.exists(temp_dir):
            try:
                shutil.rmtree(temp_dir, ignore_errors=True)
                logger.info(f"Cleaned up temp directory after sending: {temp_dir}")
            except Exception as e:
                logger.error(f"Failed to cleanup temp directory {temp_dir}: {e}")
