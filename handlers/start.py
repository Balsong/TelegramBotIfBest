from aiogram import Router, F, types
from aiogram.filters import CommandStart
from keyboards import get_main_keyboard

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 Добро пожаловать в систему жалоб.\n"
        "Здесь вы можете анонимно или открыто пожаловаться на публикацию.\n"
        "Используйте кнопки ниже для навигации.",
        reply_markup=get_main_keyboard()
    )

@router.message(F.text == "📊 Статистика")
async def show_stats_button(message: types.Message):
    # Перенаправляем на admin хендлер
    from handlers.admin import show_stats
    await show_stats(message)