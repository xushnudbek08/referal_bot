from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ChatMemberUpdated
from keyboards import menyu,Admin,inline
from config import ADMIN, ref_money as R
from base import block_user, unblock_user, add_user, add_money, get_user

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user_id = message.from_user.id
    Chat_id = message.chat.id
    username = message.from_user.username
    full_name = message.from_user.full_name
    user = get_user(user_id)

    startcommand = message.text
    referal = str(startcommand[7:]) if len(startcommand) > 7 else ""

    # Agar user oldin ro'yxatdan o'tgan bo'lsa
    if user:
        if user_id in ADMIN:
            await message.answer("👑 Salom, admiin!", reply_markup=Admin)
        await message.answer("Siz allaqachon ro'yxatdan o'tgansiz ✅")
        return

    # Admin bo'lsa
    if user_id in ADMIN:
        text = (
            "👑 Salom, admin!"
            
        )
        await message.answer(text, reply_markup=Admin)
        add_user(user_id=user_id, username=username, full_name=full_name,chat_id=Chat_id, referral_id=None)
        return

    # Oddiy foydalanuvchi bo'lsa
    text = (
        f"👋 Salom, {full_name}!\n\n"
        "Bizning botda odam chaqirib pul ishlashingiz va telefon yoki Kartaga chiqarishingiz mumkin.\n"
        "Agar sizda savollar bo‘lsa, yordam uchun admin bilan bog‘laning."
    )
    await message.answer(text, reply_markup=menyu)

    # Referal tekshiruvi
    if referal:
        if referal != str(user_id):
            add_user(user_id=user_id, username=username, full_name=full_name,chat_id=Chat_id ,referral_id=referal)

            try:
                add_money(int(referal), amount=R)
                await message.bot.send_message(
                    int(referal),
                    f"🎉 Sizning havolangiz orqali yangi foydalanuvchi qo'shildi.\n"
                    f"💰 Balansingizga {R} so'm qo'shildi."
                )
            except Exception as e:
                print(f"Xatolik: {e}")
        else:
            add_user(user_id, username, full_name, referral_id=None)
            await message.answer("❌ O'zingizni referal havolangiz orqali botga qo'sha olmaysiz!")
    else:
        add_user(user_id, username, full_name, referral_id=None)


@router.my_chat_member()  # user botni bloklaganda yoki ochganda
async def track_block(update: ChatMemberUpdated):
    new_status = update.new_chat_member.status
    user = update.from_user

    if new_status == "kicked":  # user botni blokladi
        block_user(user.id)

    elif new_status == "member":  # user qayta yoqdi
        unblock_user(user.id)

@router.message(CommandStart())
async def start(message:Message):
    userid =message.from_user.user.id
