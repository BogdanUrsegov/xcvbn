import uuid
import os
from datetime import datetime
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from bot.database.utils import update_payment_status
from .keyboards import get_payment_kb
from bot.services.crypto_bot import CryptoBotAPI
import logging


logger = logging.getLogger(__name__)

router = Router()

crypto_token = os.getenv("CRYPTO_BOT_TOKEN")
crypto = CryptoBotAPI(token=crypto_token)

@router.message(F.text == "/pay")
async def cmd_pay(message: Message):
    amount = 0.1
    asset = "USDT"
    user_id = message.from_user.id
    order_id = f"PAY_{user_id}_{uuid.uuid4().hex[:8].upper()}"

    try:
        invoice = await crypto.create_invoice(
            amount=amount,
            asset=asset,
            description=f"Пополнение #{order_id}",
            payload=order_id
        )

        # 📦 Готовый объект для БД (раскомментируй при подключении ORM)
        payment_record = {
            "order_id": order_id,
            "user_id": user_id,
            "amount": amount,
            "asset": asset,
            "crypto_invoice_id": invoice["invoice_id"],
            "status": "pending",
            "created_at": datetime.utcnow()
        }
        # await db.insert_payment(payment_record)

        kb = get_payment_kb(amount, invoice["bot_invoice_url"], invoice["invoice_id"])
        await message.answer(
            f"🧾 <b>Создан платёж</b>\n\n"
            f"🆔 ID заказа: <code>{order_id}</code>\n"
            f"💰 Сумма: <b>{amount} {asset}</b>\n"
            f"📅 Создан: <i>{datetime.now().strftime('%d.%m.%Y %H:%M')}</i>\n\n"
            f"✅ Перейдите по кнопке для оплаты в CryptoBot.\n"
            f"⏳ После оплаты нажмите «Проверить оплату».",
            reply_markup=kb,
            parse_mode="HTML"
        )
    except Exception as e:
        await message.answer(f"❌ Ошибка создания счёта: {e}")

@router.callback_query(F.data.startswith("check_invoice:"))
async def check_invoice_cb(callback: CallbackQuery):
    invoice_id = int(callback.data.split(":")[1])

    try:
        status = await crypto.get_invoice_status(invoice_id)
        
        if not status:
            await callback.answer("❌ Invoice not found or expired", show_alert=True)
            return

        if status["status"] == "paid":
            await update_payment_status(invoice_id, "paid")
            await callback.answer("✅ Payment Accepted!", show_alert=True)
            await callback.message.edit_text(
                "✅ <b>Payment Received!</b>\n\n"
                "Funds are being verified. This takes up to 60 mins (sometimes 12 hours)\n"
                "Your balance will update automatically once confirmed\n\n"
                "🙏 Thanks for your patience!"
            )
        else:
            # Сообщение с кнопкой остаётся, юзер видит статус во всплывашке
            await callback.answer(f"⏳ Status: {status['status']}. Try again later ⏳", show_alert=False)

    except Exception as e:
        logger.error(f"Error checking invoice: {e}")
        await callback.answer(f"❌ Error")