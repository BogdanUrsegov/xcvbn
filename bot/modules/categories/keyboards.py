from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from .categories import CATEGORIES


CALL_PREVIEW = "prev1ew"


categories_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text=cat.title, callback_data=cat.callback)]
        for cat in CATEGORIES
    ] + [[InlineKeyboardButton(text="PREV1EW 👀", callback_data=CALL_PREVIEW)]]
)