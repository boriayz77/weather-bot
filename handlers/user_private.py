import logging

from aiogram import F, types, Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ChatJoinRequest


main_bot_router = Router()



@main_bot_router.message(CommandStart())
async def command_start_bot(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "👋 Привет! Я бот прогноза погоды.\n\n"
        "Я могу подсказать текущую погоду и краткий прогноз:\n"
        "• Напиши: /weather <город>\n"
        "• Или просто отправь мне свою 📍 геолокацию\n\n"
        "Также ты можешь переключать единицы измерения:\n"
        "• /celsius → показывать в °C\n"
        "• /fahrenheit → показывать в °F\n\n"
        "Попробуй прямо сейчас! 😉"
    )







