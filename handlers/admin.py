from aiogram import Router, types
from aiogram.filters import Command
from config import ADMIN_IDS
from database import db

router = Router()

@router.message(Command("stats"))
async def show_stats(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("⛔ У вас нет прав для просмотра статистики.")
        return

    stats = await db.get_stats()
    if not stats:
        await message.answer("📊 Жалоб пока не поступало.")
        return

    text = "📊 <b>Статистика жалоб:</b>\n"
    for reason, count in stats.items():
        text += f"• {reason}: <b>{count}</b>\n"
    
    await message.answer(text, parse_mode="HTML")