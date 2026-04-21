from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

def get_main_keyboard():
    """Главное меню"""
    kb = ReplyKeyboardBuilder()
    kb.button(text="📝 Подать жалобу")
    kb.button(text="📊 Статистика")
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)

def get_reason_keyboard():
    """Клавиатура причин жалобы"""
    kb = InlineKeyboardBuilder()
    reasons = [
        ("🤥 Фейк/дезинформация", "fake"),
        ("😠 Оскорбления", "insult"),
        ("📢 Спам", "spam"),
        ("📌 Другое", "other"),
    ]
    for text, data in reasons:
        kb.button(text=text, callback_data=data)
    kb.adjust(2)
    
    kb.button(text="⬅️ Назад", callback_data="back")
    
    return kb.as_markup()

def get_back_keyboard():
    """Клавиатура с кнопкой назад (для отмены)"""
    kb = InlineKeyboardBuilder()
    kb.button(text="⬅️ Назад", callback_data="back_to_main")
    return kb.as_markup()