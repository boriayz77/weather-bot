from aiogram import Router
from aiogram.types import Message

from text_message.text_message import get_unknown_command_message

help_router = Router()


@help_router.message()
async def command_unknown_bot(message: Message)-> None:
    await message.answer(
        get_unknown_command_message(),
    )