from datetime import datetime, timedelta
import os
from aiogram import Router, types
from aiogram.filters import Command
from bot.database.utils import user_checker, add_user
from bot.database.utils import check_user_agreement
from bot.scheduler.scheduler import scheduler
from bot.scheduler.delete_message import delete_telegram_msg
from ..keyboards.inline_keyboards import agree_menu
from bot.modules.categories.keyboards import categories_menu


param_start = os.getenv("START_PARAM")
router = Router()


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    telegram_id = message.from_user.id

    # Проверяем, существует ли пользователь
    is_user = await user_checker(telegram_id)

    if not is_user:
        start_param = message.text.split(maxsplit=1)[1] if len(message.text.split()) > 1 else None
        if start_param == param_start:
            await add_user(telegram_id)
            await message.answer(
                "👇 <i>Click the button below to agree to the <a href=\"https://telegra.ph/Policy-04-11-12\">terms</a> and continue.</i>",
                reply_markup=agree_menu,
                disable_web_page_preview=True
            )
    else:
        if await check_user_agreement(telegram_id):
            
            mess = await message.answer(
                "Welcome back!\n\n"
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
            await message.answer(
                "👇 <i>Please agree to the <a href=\"https://telegra.ph/Policy-04-11-12\">terms</a> to continue.</i>",
                reply_markup=agree_menu,
                disable_web_page_preview=True
            )