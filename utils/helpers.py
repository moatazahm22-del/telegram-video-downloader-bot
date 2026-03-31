import logging

logger = logging.getLogger(__name__)


async def safe_delete_message(bot, chat_id, message_id):
    try:
        await bot.delete_message(chat_id, message_id)
    except Exception:
        pass
