from bot.database.models import PaymentRecord, User
from bot.database.session import AsyncSessionLocal
from sqlalchemy import func, select

async def all_info() -> dict:
    async with AsyncSessionLocal() as session:
        total_users = await session.scalar(select(func.count(User.id))) or 0
        total_orders = await session.scalar(select(func.count(PaymentRecord.id))) or 0

        paid_count, paid_sum = (await session.execute(
            select(
                func.count(PaymentRecord.id),
                func.coalesce(func.sum(PaymentRecord.amount), 0)
            ).where(PaymentRecord.status == 'paid')  # замените на ваш статус успеха
        )).one()

        return {
            "total_users": total_users,
            "total_orders": total_orders,
            "paid_orders_count": paid_count,
            "paid_orders_sum": float(paid_sum)
        }