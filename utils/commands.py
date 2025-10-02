from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeDefault


async def set_commands(bot: Bot):
    """
    Устанавливает список команд для бота в меню Telegram.
    """
    commands = [
        BotCommand(
            command="start",
            description="👋 Приветственное меню"
        ),
        BotCommand(
            command="celsius",
            description="🌡 Показать температуру в °C"
        ),
        BotCommand(
            command="fahrenheit",
            description="🌡 Показать температуру в °F"
        ),
    ]
    await bot.set_my_commands(commands, scope=BotCommandScopeDefault())
