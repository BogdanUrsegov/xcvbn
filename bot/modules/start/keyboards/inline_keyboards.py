from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Constants
AGREE_TERMS_CALLBACK = "agree_terms"

agree_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Agree ✅", callback_data=AGREE_TERMS_CALLBACK)],
    ]
)