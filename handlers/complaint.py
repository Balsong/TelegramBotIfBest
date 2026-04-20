from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from states import ComplaintState
from keyboards import get_reason_keyboard
from database import db
from utils.notify import notify_moderators
from aiogram import Bot

router = Router()

@router.message(F.text == "📝 Подать жалобу")
async def start_complaint(message: types.Message, state: FSMContext):
    await state.set_state(ComplaintState.waiting_url)
    await message.answer("🔗 Отправьте ссылку на публикацию:")

@router.message(ComplaintState.waiting_url)
async def process_url(message: types.Message, state: FSMContext):
    url = message.text.strip()
    if not url.lower().startswith(("http://", "https://")):
        await message.answer("⚠️ Пожалуйста, отправьте корректную ссылку (начинается с http/https):")
        return
    
    await state.update_data(url=url)
    await state.set_state(ComplaintState.waiting_reason)
    await message.answer("📋 Выберите причину жалобы:", reply_markup=get_reason_keyboard())

@router.callback_query(ComplaintState.waiting_reason)
async def process_reason(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(reason=callback.data)
    await state.set_state(ComplaintState.waiting_comment)
    await callback.answer()
    await callback.message.answer("💬 Дополнительный комментарий (необязательно, отправьте `-`, если нет):")

@router.message(ComplaintState.waiting_comment)
async def process_comment(message: types.Message, state: FSMContext, bot: Bot):
    comment = message.text if message.text != "-" else None
    data = await state.get_data()

    # Сохранение в БД
    await db.add_complaint(
        user_id=message.from_user.id,
        username=message.from_user.username,
        url=data["url"],
        reason=data["reason"],
        comment=comment
    )

    # Уведомление модераторам
    success = await notify_moderators(
        bot=bot,
        user_id=message.from_user.id,
        username=message.from_user.username,
        url=data["url"],
        reason=data["reason"],
        comment=comment
    )

    if success:
        await message.answer("✅ Ваша жалоба успешно принята. Спасибо за обращение!")
    else:
        await message.answer("✅ Жалоба сохранена, но возникла проблема с уведомлением модераторов.")

    await state.clear()