from aiogram import Dispatcher
from .user import register_user_handlers
from .admin import register_admin_handlers

def register_all_handlers(dp: Dispatcher):
    """
    Registers all bot handlers (user and admin).
    """
    register_user_handlers(dp)
    register_admin_handlers(dp)
