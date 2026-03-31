import logging
import asyncio
from aiogram import Bot, Dispatcher, executor
from aiogram.contrib.middlewares.logging import LoggingMiddleware

from config import BOT_TOKEN, LOG_FILE
from database.db import init_db
from handlers import register_all_handlers
from utils.logging_setup import setup_logging

# Initialize logging
setup_logging(LOG_FILE)
logger = logging.getLogger(__name__)

async def on_startup(dp):
    """
    Actions to perform on bot startup.
    """
    logger.info("Bot is starting up...")
    # Initialize database
    init_db()
    # Register all handlers
    register_all_handlers(dp)
    logger.info("Bot is ready and polling.")

async def on_shutdown(dp):
    """
    Actions to perform on bot shutdown.
    """
    logger.info("Bot is shutting down...")
    # Close bot session
    await dp.bot.close()
    # Close storage if any
    await dp.storage.close()
    await dp.storage.wait_closed()
    logger.info("Bot shutdown complete.")

def main():
    """
    Main entry point for the bot.
    """
    if not BOT_TOKEN:
        logger.critical("BOT_TOKEN is not set in environment variables!")
        return

    # Initialize Bot and Dispatcher
    bot = Bot(token=BOT_TOKEN, parse_mode='HTML')
    dp = Dispatcher(bot)
    
    # Setup middleware
    dp.middleware.setup(LoggingMiddleware())

    # Start polling
    try:
        executor.start_polling(
            dp, 
            skip_updates=True, 
            on_startup=on_startup, 
            on_shutdown=on_shutdown
        )
    except Exception as e:
        logger.critical(f"Bot crashed: {e}")

if __name__ == '__main__':
    main()
