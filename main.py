import asyncio
import logging
import sys
from os import getenv

from aiohttp import web
from dotenv import load_dotenv, find_dotenv

from utils.commands import set_commands

load_dotenv(find_dotenv())
from handlers.user_private import main_bot_router
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

# Bot token can be obtained via https://t.me/BotFather
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()
app = web.Application()
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp.include_routers(
    main_bot_router,

)






async def main() -> None:
    # Initialize Bot instance with default bot properties which will be passed to all API calls
    # And the run events dispatching
    await set_commands(bot)
    await asyncio.gather(
        dp.start_polling(bot),
    )



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())