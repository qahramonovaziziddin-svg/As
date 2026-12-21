import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram.enums import ChatAction
from dotenv import load_dotenv
from openai import AsyncOpenAI

from database import init_db, get_history, add_message, clear_history, get_user_count

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip()
ADMIN_ID = int(os.getenv("ADMIN_ID", "0") or "0")
MAX_HISTORY = int(os.getenv("MAX_HISTORY", "12"))

if not BOT_TOKEN or not OPENAI_API_KEY:
    raise RuntimeError("BOT_TOKEN va OPENAI_API_KEY .env faylida kiritilishi kerak.")

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
ai = AsyncOpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
Sen foydali, xushmuomala va aniq javob beradigan ko'p tilli AI yordamchisan.
Foydalanuvchining tilida javob ber. Kerak bo'lsa misollar bilan tushuntir.
Agar savol noaniq bo'lsa, aniqlashtiruvchi savol ber. Bilmagan narsangni to'qib chiqarmagin.
Zararli yoki noqonuniy ishlarni bajarishga yo'l-yo'riq bermagin.
"""

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum! 🤖\\n\\n"
        "Men sizning AI yordamchingizman. Menga savol yozing — "
        "tarjima, ta'lim, matn yozish, dasturlash va boshqa mavzularda yordam beraman.\\n\\n"
        "Buyruqlar:\\n"
        "/help — yordam\\n"
        "/reset — suhbat xotirasini tozalash"
    )

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "📌 Nimalarda yordam bera olaman?\\n"
        "• Savollarga javob berish\\n"
        "• Ingliz tili va tarjima\\n"
        "• Matn yozish va tahrirlash\\n"
        "• Dasturlashni tushuntirish\\n"
        "• Reja va g'oyalar ishlab chiqish\\n\\n"
        "Suhbatni yangidan boshlash: /reset"
    )

@dp.message(Command("reset"))
async def reset_cmd(message: Message):
    await clear_history(message.from_user.id)
    await message.answer("✅ Suhbat xotirasi tozalandi. Yangi mavzudan boshlashimiz mumkin!")

@dp.message(Command("stats"))
async def stats_cmd(message: Message):
    if not ADMIN_ID or message.from_user.id != ADMIN_ID:
        return
    count = await get_user_count()
    await message.answer(f"📊 Bot foydalanuvchilari: {count}")

@dp.message(F.text)
async def chat(message: Message):
    user_id = message.from_user.id
    prompt = message.text.strip()
    if not prompt:
        return

    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    try:
        history = await get_history(user_id, limit=MAX_HISTORY)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(history)
        messages.append({"role": "user", "content": prompt})

        response = await ai.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages,
            temperature=0.7,
        )
        answer = response.choices[0].message.content or "Kechirasiz, javob tayyorlay olmadim."

        await add_message(user_id, "user", prompt)
        await add_message(user_id, "assistant", answer)

        # Telegram message limit is 4096 characters.
        for start in range(0, len(answer), 4000):
            await message.answer(answer[start:start + 4000])

    except Exception:
        logging.exception("AI request failed")
        await message.answer(
            "⚠️ Hozircha javob olishda xatolik yuz berdi. "
            "Birozdan keyin qayta urinib ko'ring."
        )

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
