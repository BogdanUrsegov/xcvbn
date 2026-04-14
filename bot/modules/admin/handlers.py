import os
from aiogram import Router, F
from aiogram.types import Message


import logging

from bot.database.utils import all_info


ADMIN_ID = os.getenv("ADMIN_ID")

logger = logging.getLogger(__name__)

router = Router()

@router.message(F.text == "/stats")
async def cmd_pay(message: Message):
    user_id = message.from_user.id
    if str(user_id) != ADMIN_ID:
        await message.answer("❌ You are not authorized to use this command.")
        return
    else:
        stats = await all_info()
        text = (
        "📊 <b>Статистика</b>\n\n"
        f"👥 Пользователей: <code>{stats['total_users']}</code>\n"
        f"📦 Ордеров: <code>{stats['total_orders']}</code>\n"
        f"✅ Оплачено: <code>{stats['paid_orders_count']}</code>\n"
        f"💰 Сумма: <code>{stats['paid_orders_sum']:,.2f} USDT</code>"
    )
        await message.answer(text)
