from aiogram import Bot
from datetime import datetime
from config import MOD_CHAT_ID, ANONYMOUS_MODE

async def notify_moderators(bot: Bot, user_id: int, username: str, url: str, reason: str, comment: str):
    """Отправка уведомления модераторам"""
    user_info = "🕵️ Анонимно" if ANONYMOUS_MODE else f"👤 ID: `{user_id}` | @{username or 'Нет username'}"
    
    mod_text = (
        f"🚨 <b>Новая жалоба!</b>\n"
        f"{user_info}\n"
        f"🔗 Ссылка: {url}\n"
        f"📝 Причина: {reason}\n"
        f"💬 Комментарий: {comment or 'Нет'}\n"
        f"⏰ Время: {datetime.now().strftime('%d.%m.%Y %H:%M')}"
    )
    
    try:
        await bot.send_message(MOD_CHAT_ID, mod_text, parse_mode="HTML")
        return True
    except Exception as e:
        return False