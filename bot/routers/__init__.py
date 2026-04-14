from aiogram import Router
from bot.modules.start import router as start_router
from bot.modules.payments import router as payments_router
from bot.modules.categories import router as categories_router
from bot.modules.admin import router as admin_router


router = Router()
router.include_routers(
                        start_router,
                        payments_router,
                        categories_router,
                        admin_router
                    )


__all__ = ["router"]