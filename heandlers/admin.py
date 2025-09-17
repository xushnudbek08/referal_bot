from aiogram import Router, F
from aiogram.types import Message
from keyboards import menyu ,withdraw_kb
from config import Bot_nikc
from base import get_blocked_users, get_chatid_all,get_withdrawals_list
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

class xabar(StatesGroup):
    broadcast_message = State()


admin = Router()

@admin.message(F.text == "Statistika📊")
async def stats(message: Message):
    block =get_blocked_users()

    await message.answer(f"Botni bloclaganlar soni {block} ta")


@admin.message(F.text == "Xabar yuborish📢")
async def broadcast(message: Message, state: FSMContext):
    await message.answer("Xabar matnini kiriting:")
    await state.set_state(xabar.broadcast_message)



@admin.message(xabar.broadcast_message)
async def process_broadcast(message: Message, state: FSMContext):
    text = message.text
    users = get_chatid_all()
    success_count = 0
    fail_count = 0

    for user in users:
        user_id = user[0]
        try:
            await message.bot.send_message(user_id, text)
            success_count += 1
        except Exception as e:
            print(f"Xatolik {user_id} ga xabar yuborishda: {e}")
            fail_count += 1

    await message.answer(f"Xabar yuborildi!\nMuvaffaqiyatli: {success_count}\nMuvaffaqiyatsiz: {fail_count}")
    await state.clear()



@admin.message(F.text == "Pulni chiqarganlar")
async def pulyechish(message: Message):
    withdrawals = get_withdrawals_list()
    if not withdrawals:
            await message.answer("Hozircha pulni chiqarganlar yo'q.")
            
    else:
        text = "Pulni chiqarganlar ro'yxati:\n\n"
        for wd in withdrawals:
            text += (f"User ID: {wd['user_id']}\n"
                     f"To'lov usuli: {wd['payment_method']}\n"
                     f"To'lov summasi: {wd['sum']}\n"
                     
                     "-----------------------\n")
        await message.answer(text)
   