import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

# ВАЖНО: Замените данные ниже на свои!
API_TOKEN = '8580518969:AAHcbZaqYDzxwTJhCLdemu2oeMLKBr8EHJs'
YOUR_ID = 2124378654  # Ваш ID из бота @userinfobot

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="Заказать Омлет 🍳")],
        [types.KeyboardButton(text="Заказать Кашу 🥣")],
        [types.KeyboardButton(text="Заказать Кофе ☕️")]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
    await message.answer("Доброе утро! Что приготовить?", reply_markup=keyboard)

@dp.message(F.text.startswith("Заказать"))
async def handle_order(message: types.Message):
    await message.answer("Заказ принят! Информация передана.")
    
    # Отправка вам сообщения о заказе
    await bot.send_message(
        YOUR_ID, 
        f"🔔 НОВЫЙ ЗАКАЗ!\n\nВыбрано: {message.text}\nОт: @{message.from_user.username or 'анонима'}"
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
