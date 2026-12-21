# AI Telegram Assistant

Professional boshlang'ich Telegram AI yordamchi bot.

## Imkoniyatlar
- AI bilan ko'p tilli suhbat
- Ingliz tili, tarjima, matn va dasturlash bo'yicha yordam
- Har bir foydalanuvchi uchun alohida suhbat tarixi (SQLite)
- `/start`, `/help`, `/reset`
- Admin uchun `/stats`

## 1. Talablar
- Python 3.10+
- Telegram bot tokeni
- OpenAI API kaliti va API billing/usage sozlamalari

## 2. O'rnatish

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## 3. Kalitlarni sozlash

`.env.example` faylidan nusxa olib `.env` deb nomlang. So'ng:
- `BOT_TOKEN` — @BotFather bergan token
- `OPENAI_API_KEY` — OpenAI API kaliti
- `OPENAI_MODEL` — API hisobingizda mavjud model nomi
- `ADMIN_ID` — ixtiyoriy Telegram raqamli ID

Kalitlarni hech kimga yubormang va GitHub'ga yuklamang.

## 4. Ishga tushirish

Loyiha papkasida:

```bash
python -m bot.main
```

Bot ishlashi uchun terminal oynasi ochiq turishi kerak. 24/7 ishlashi uchun VPS yoki mos cloud hostingga deploy qiling.

## Xavfsizlik eslatmalari
- `.env` faylini ommaga ulashmang.
- API xarajatlarini OpenAI platformasida limitlang va kuzating.
- Ishga tushirishdan oldin `OPENAI_MODEL` qiymati hisobingizda mavjudligini tekshiring.
- Bu starter loyiha; ommaviy ishga tushirishdan oldin rate limit, monitoring, maxfiylik siyosati va zaxira nusxalarini qo'shing.
