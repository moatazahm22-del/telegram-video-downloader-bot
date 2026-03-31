import logging
import asyncio
from aiogram import types, Dispatcher
from aiogram.utils.exceptions import BotBlocked, ChatNotFound, RetryAfter, UserDeactivated, TelegramAPIError
from config import ADMIN_ID
from database.db import add_user, get_all_users, get_user_count

logger = logging.getLogger(__name__)

async def stats_cmd(message: types.Message):
    """
    Handles the /stats command for admins.
    """
    try:
        user_id = message.from_user.id
        add_user(user_id)
        
        if ADMIN_ID and user_id != ADMIN_ID:
            return await message.reply('⛔ <b>Admin only.</b>', parse_mode='HTML')
            
        count = get_user_count()
        await message.reply(f'👥 <b>Total users:</b> {count}', parse_mode='HTML')
    except Exception as e:
        logger.error(f"Stats handler failed: {e}")

async def broadcast_cmd(message: types.Message):
    """
    Handles the /broadcast command for admins.
    """
    try:
        user_id = message.from_user.id
        add_user(user_id)
        
        if ADMIN_ID and user_id != ADMIN_ID:
            return await message.reply('⛔ <b>Admin only.</b>', parse_mode='HTML')
            
        text = message.get_args()
        if not text:
            return await message.reply('⚠️ <b>Usage:</b> <code>/broadcast your message here</code>', parse_mode='HTML')
            
        users = get_all_users()
        sent = 0
        failed = 0
        
        status_msg = await message.reply(f'📢 <b>Broadcast started</b> to {len(users)} users...', parse_mode='HTML')
        
        for uid in users:
            try:
                await message.bot.send_message(uid, text)
                sent += 1
                # Sleep to avoid flood limits (approx 30 messages per second)
                await asyncio.sleep(0.05)
            except (BotBlocked, ChatNotFound, UserDeactivated):
                failed += 1
            except RetryAfter as e:
                await asyncio.sleep(e.timeout)
                # Retry once after timeout
                try:
                    await message.bot.send_message(uid, text)
                    sent += 1
                except Exception:
                    failed += 1
            except TelegramAPIError as e:
                logger.warning(f"Telegram API error for user {uid}: {e}")
                failed += 1
            except Exception as e:
                logger.error(f"Unexpected error broadcasting to {uid}: {e}")
                failed += 1
                
        try:
            await message.bot.delete_message(message.chat.id, status_msg.message_id)
        except Exception:
            pass
            
        await message.reply(
            f"✅ <b>Broadcast finished.</b>\n\n"
            f"📤 <b>Sent:</b> {sent}\n"
            f"❌ <b>Failed:</b> {failed}",
            parse_mode='HTML'
        )
    except Exception as e:
        logger.error(f"Broadcast handler failed: {e}")
        await message.reply("❌ <b>Broadcast failed.</b> Check logs for details.", parse_mode='HTML')

def register_admin_handlers(dp: Dispatcher):
    dp.register_message_handler(stats_cmd, commands=['stats'])
    dp.register_message_handler(broadcast_cmd, commands=['broadcast'])
