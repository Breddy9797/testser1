import os

from aiogram.filters import CommandStart
from aiogram.fsm.state import StatesGroup, State
from dotenv import load_dotenv
import asyncio
from aiogram import Bot, Dispatcher,types,F

load_dotenv(override=True)
BOT_TOKEN = os.getenv('BOT_TOKEN')
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# class Test(StatesGroup):
#     ism = State()
#     familiya = State()
#     nomer = State()





@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(f"Botga xush kelibsiz")
    await bot.send_message(chat_id=81039470, text=f"Sizning botingizni: {message.from_user.full_name} uning idsi: {message.from_user.id}")

@dp.message(F.text.startswith('/'))
async def murojaat(message: types.Message):
    await message.forward(chat_id=81039470)
    await message.answer("Murojaatingiz jo'natildi")

@dp.message(F.reply_to_message)
async def javob_qaytarish(message: types.Message):
    user_id =message.reply_to_message.forward_from.id
    await bot.send_message(chat_id=user_id,text=f"{message.text}")





async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())