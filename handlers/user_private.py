from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from handlers.help_router import help_router
from handlers.weather_router import weather_router
from text_message.text_message import get_start_message

main_bot_router = Router()

main_bot_router.include_routers(
    weather_router,
            help_router

)

@main_bot_router.message(CommandStart())
async def command_start_bot(message: Message) -> None:
    await message.answer(
        get_start_message(),
    )

@main_bot_router.message(Command("celsius"))
async def set_celsius(message: Message, state: FSMContext)-> None:
    await state.update_data(units="celsius")
    await message.answer("🌡️ Теперь температура будет показываться в °C.")

@main_bot_router.message(Command("fahrenheit"))
async def set_fahrenheit(message: Message, state: FSMContext)-> None:
    await state.update_data(units="fahrenheit")
    await message.answer("🌡️ Теперь температура будет показываться в °F.")











