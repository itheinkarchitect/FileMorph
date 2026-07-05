import asyncio

from utils.config import TOKEN

from aiogram import Bot, Dispatcher
from bot.handlers import router


bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(router)

async def main():
    print("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")