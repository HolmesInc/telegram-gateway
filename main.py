import sys
import asyncio
import logging
from os import getenv

from aiogram.types import Message
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties

TELEGRAM_BOT_ACCESS_TOKEN = getenv("TELEGRAM_BOT_ACCESS_TOKEN", None)
if TELEGRAM_BOT_ACCESS_TOKEN is None:
    raise ValueError("TELEGRAM_BOT_ACCESS_TOKEN environment variable is not set")

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """
    This handler receives messages with `/start` command
    """
    chat_id = message.chat.id
    await message.answer(
        f"Hello, {html.bold(message.from_user.full_name)}!\nPlease, copy your chat id to use it for DataDrive"
    )
    await message.answer(str(chat_id))


async def main() -> None:
    # Initialize Bot instance with default bot properties which will be passed to all API calls
    bot = Bot(token=TELEGRAM_BOT_ACCESS_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    # And the run events dispatching
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
