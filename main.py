import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import start, complaint, admin

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Регистрация роутеров
dp.include_router(start.router)
dp.include_router(complaint.router)
dp.include_router(admin.router)

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot, skip_updates=True)

if __name__ == "__main__":  
    asyncio.run(main())