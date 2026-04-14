from datetime import datetime, timedelta
from aiogram import Router, F
from aiogram.types import CallbackQuery
from bot.database.utils import user_checker, update_user_agreement
from bot.scheduler.scheduler import scheduler
from bot.scheduler.delete_message import delete_telegram_msg
from ..keyboards.inline_keyboards import AGREE_TERMS_CALLBACK
from bot.modules.categories.keyboards import categories_menu


router = Router()

@router.callback_query(F.data == AGREE_TERMS_CALLBACK)
async def agree_terms_cb(callback: CallbackQuery):
    telegram_id = callback.from_user.id

    # Проверяем, существует ли пользователь
    is_user = await user_checker(telegram_id)

    if is_user:
        # Обновляем статус согласия в БД
        await update_user_agreement(telegram_id)
        text = "✅ You have agreed to the terms!"
        await callback.answer(text, show_alert=True)
        await callback.message.edit_text(text=text, reply_markup=None)  # Удаляем клавиатуру
        mess = await callback.message.answer(
            "Welcome!\n\n"
            "Choose the option that suits you 👇", 
            reply_markup=categories_menu)
        chat_id = mess.chat.id
        mess_id = mess.message_id
        scheduler.add_job(
            func=delete_telegram_msg,
            trigger='date',
            run_date=datetime.now() + timedelta(minutes=30),
            id=f'dltmsg_{chat_id}_{mess_id}',
            kwargs={'chat_id': chat_id, 'message_id': mess_id}
        )
    else:
        await callback.answer("❌ User not found. Please start the bot with /start.", show_alert=True)