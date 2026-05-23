import os
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from dotenv import load_dotenv

# .env fayldan o'zgaruvchilarni yuklash
load_dotenv(override=True)
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Render avtomat beradigan ichki PORT
PORT = int(os.getenv("PORT", 8080))

# Render saytining manzili (buni 4-bosqichda bilib olamiz va Render paneliga kiritamiz)
WEBHOOK_HOST = os.getenv("WEBHOOK_HOST")
WEBHOOK_PATH = f"/webhook/{BOT_TOKEN}"
WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# SIZNING BOT KODINGIZ (O'zgarishsiz qoldi)
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Botga xush kelibsiz")
    await bot.send_message(chat_id=81039470,
                           text=f"Sizning botingizni: {message.from_user.full_name} uning idsi: {message.from_user.id}")


@dp.message(F.text.startswith('/'))
async def murojaat(message: types.Message):
    await message.forward(chat_id=81039470)
    await message.answer("Murojaatingiz jo'natildi")


@dp.message(F.reply_to_message)
async def javob_qaytarish(message: types.Message):
    # Foydalanuvchi profilini yashirgan bo'lishi mumkinligini tekshirish
    if message.reply_to_message.forward_from:
        user_id = message.reply_to_message.forward_from.id
        await bot.send_message(chat_id=user_id, text=f"{message.text}")
    else:
        await message.answer("Xatolik: Foydalanuvchi o'z akkauntini yashirgan, unga javob qaytarib bo'lmaydi.")


# Bot ishga tushganda Telegram'ga Webhook manzilini bog'lash buyrug'i
async def on_startup(bot: Bot) -> None:
    await bot.set_webhook(url=WEBHOOK_URL)


# Loyihani ishga tushiruvchi asosiy qism (Render uchun veb-server)
def main():
    dp.startup.register(on_startup)

    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(dispatcher=dp, bot=bot)
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)

    setup_application(app, dp, bot=bot)
    web.run_app(app, host="0.0.0.0", port=PORT)


if __name__ == '__main__':
    main()