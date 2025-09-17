from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Botni kanalga ulash", url=f"https://t.me/Bot_nikc?start=ref12345")],
        [InlineKeyboardButton(text="Ortga⬅️", callback_data="back")]
    ]
)
# Kontakt yuborish tugmasi
# qantaqt = ReplyKeyboardMarkup(
#     keyboard=[
#         [KeyboardButton(text="📱 Kantaqtingizni yuboring", request_contact=True)]
#     ],
#     resize_keyboard=True
# )

# Asosiy menyu
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menyu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📋 Mening balansim")],
        [KeyboardButton(text="👥 Do‘st chaqirish"), KeyboardButton(text="💳 Pul chiqarish")],
        [KeyboardButton(text="chiradigan pulim"), KeyboardButton(text="Yordam❓")],
        
    ],
    resize_keyboard=True
)


withdraw_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💳 Karta"), KeyboardButton(text="📱 Telefon")],
        [KeyboardButton(text="ortga⬅️")]

    ],
    resize_keyboard=True
)


Admin=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Statistika📊")],
        [KeyboardButton(text="Xabar yuborish📢"),KeyboardButton(text="Pulni chiqarganlar")],
        [KeyboardButton(text="💳 Pul chiqarish")]
        ],
        resize_keyboard=True
)




