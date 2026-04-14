import os
import uuid
from datetime import datetime, timedelta
from aiogram import Bot, Router, F
from aiogram.types import CallbackQuery
from bot.database.utils import insert_payment
from bot.modules.payments.keyboards import get_payment_kb
from .keyboards import CALL_PREVIEW
from bot.scheduler.scheduler import scheduler
from bot.scheduler.delete_message import delete_telegram_msg
from bot.services.crypto_bot import CryptoBotAPI
from .categories import CATS_MAP
import logging

logger = logging.getLogger(__name__)

router = Router()
crypto = CryptoBotAPI(token=os.getenv("CRYPTO_BOT_TOKEN"))


@router.callback_query(F.data == CALL_PREVIEW)
async def hadle_preview(callback: CallbackQuery):
    await callback.message.answer("↘️ Proof & Preview - https://t.me/+1mhkArXpzoZlMGVi", disable_web_page_preview=True)

@router.callback_query(F.data.in_(CATS_MAP.keys()))
async def category_purchase_cb(callback: CallbackQuery, bot: Bot):
    cat = CATS_MAP[callback.data]
    user_id = callback.from_user.id
    order_id = f"{uuid.uuid4().hex[:8].upper()}"

    try:
        invoice = await crypto.create_invoice(
            amount=cat.price,
            asset="USDT",
            description=order_id,
            payload=order_id
        )

        payment_record = {
            "order_id": order_id,
            "user_id": user_id,
            "category": callback.data,
            "amount": cat.price,
            "crypto_invoice_id": invoice["invoice_id"],
            "status": "pending"
        }
        await insert_payment(payment_record)

        price_text = f"<s>{cat.original_price}</s> -> {cat.price} USDT" if cat.original_price else f"{cat.price} USDT"
        now = datetime.now().strftime("%d.%m.%Y %H:%M")

        text = (
            f"<b>{cat.title}</b>\n\n"
            f"<b>{price_text} • FOREVER</b>\n\n"
            f"<code>{order_id}</code>\n\n"
            f"<i>{now}</i>\n\n"
            f"✅ Tap below to pay via CryptoBot\n\n"
            "<u>Pay with USDT (TRC-20) for anonymity & speed</u> 🔒\n\n"
            f"⏳ After payment, press <b>'Check Payment'</b>"
        )

        mess = await callback.message.answer(text, reply_markup=get_payment_kb(cat.price, invoice["bot_invoice_url"], invoice["invoice_id"]))
        await callback.answer()

        chat_id = mess.chat.id
        mess_id = mess.message_id
        scheduler.add_job(
            func=delete_telegram_msg,
            trigger='date',
            run_date=datetime.now() + timedelta(minutes=20),
            id=f'dltmsg_{chat_id}_{mess_id}',
            kwargs={'chat_id': chat_id, 'message_id': mess_id}
        )
    except Exception as e:
        logger.error(f"Invoice creation failed: {e}")
        await callback.message.answer(f"❌ Invoice creation failed: {e}")