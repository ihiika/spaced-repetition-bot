import asyncio
import logging

from aiogram import Bot, Dispatcher
from bot.config import BOT_TOKEN
from bot.handlers.commands import router

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

dp = Dispatcher()
dp.include_router(router)
logger = logging.getLogger(__name__)

async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)
f
if __name__ == '__main__':
    asyncio.run(main())