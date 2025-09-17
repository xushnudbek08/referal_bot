from aiogram import Router,F
from aiogram.types import Message
from keyboards import menyu ,inline
from config import Bot_nikc
from base import get_money,get_referal_count ,withdraw_user_money,get_withdrawals_metod_money
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
import asyncio
class WithdrawState(StatesGroup):
    payment_method = State()
    


router = Router()   

@router.message(F.text == "ortga⬅️")
async def ortga(message: Message):
    await message.answer("Bosh menyu",reply_markup=menyu)


@router.message(F.text == "👥 Do‘st chaqirish")
async def referal(message: Message):
    text =(f"https://t.me/{Bot_nikc}?start="+str(message.from_user.id))
    await message.answer(
        text 
    )



@router.message(F.text == "📋 Mening balansim")
async def balans(message: Message):
    user_id = message.from_user.id
    money = get_money(user_id)
    referal_count = get_referal_count(user_id)

    await message.answer(
        f"Sizning balansingiz: {money} so'm\n"
        f"Chaqirgan odamlaringiz soni: {referal_count} ta"
    )


@router.message(F.text == "💳 Pul chiqarish")
async def pulyechish(message: Message, state: FSMContext):
    user_id = message.from_user.id
    money = get_money(user_id)

    if money != 0:
        await message.answer("Pulni yechish uchun quyudgai tolov usularini tanlang:")
        

    else:
        await message.answer("Sizning balansingizda pul yo'q! Do'stlaringizni taklif qiling va daromad oling.",reply_markup=menyu)
        
    

@router.message(F.text == "💳 Karta")
async def karta(message: Message, state: FSMContext):
    await message.answer("Iltimos, kartangiz raqamini kiriting (masalan: 8600 1234 5678 9012):")
    await state.set_state(WithdrawState.payment_method)

@router.message(WithdrawState.payment_method)
async def process_payment_method(message: Message, state: FSMContext):
    payment_method = message.text
    user_id = message.from_user.id

    # Foydalanuvchining pulini yechib olish va Withdrawals jadvaliga qo'shish
    success = withdraw_user_money(user_id, payment_method)

    if success:
        await message.answer(f"Sizning so'rovingiz qabul qilindi! Tez orada {payment_method} ga pul o'tkaziladi.",reply_markup=menyu)
    else:
        await message.answer("Sizning balansingizda pul yo'q yoki boshqa muammo yuz berdi.",reply_markup=menyu)

    await state.clear()


@router.message(F.text == "📱 Telefon")
async def telefon(message: Message):
    await message.answer("Iltimos, telefon raqamingizni kiriting (masalan: +998901234567):")
    await WithdrawState.payment_method.set()  # Telefon uchun ham payment_method holatiga o'tamiz

@router.message(WithdrawState.payment_method)
async def process_phone_number(message: Message, state: FSMContext):
    phone_number = message.text
    user_id = message.from_user.id

    # Foydalanuvchining pulini yechib olish va Withdrawals jadvaliga qo'shish
    success = withdraw_user_money(user_id, phone_number)

    if success:
        await message.answer(f"Sizning so'rovingiz qabul qilindi! Tez orada {phone_number} ga pul o'tkaziladi.",reply_markup=menyu)
    else:
        await message.answer("Sizning balansingizda pul yo'q yoki boshqa muammo yuz berdi.",reply_markup=menyu)

    await state.clear()


@router.message(F.text == "chiradigan pulim")
async def chiradigan(message: Message):
    money = get_withdrawals_metod_money(user_id=message.from_user.id)
    await message.answer(f"Sizning chiqargan pulingiz: {money} so'm\nAdmin pulingizni 24 soat ichida chiqaradi.")
