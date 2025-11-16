from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime
import asyncio

API_TOKEN = '8257281155:AAG6OyThvbYLyG2nkOYWZCkxuyHOcmWM0rY'  # <-- замени на свой токен
MINI_APP_LINK = 'https://your-miniapp-url.com'  # <-- замени на свою ссылку

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

main_kb = ReplyKeyboardMarkup(
    resize_keyboard=True,
    keyboard=[
        [KeyboardButton(text='🧑‍🎓 Профиль')],
        [KeyboardButton(text='📱 Приложение')]
    ]
)

user_profiles = {}

@dp.message(Command("start"))
async def start_handler(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username or 'Гость'
    if user_id not in user_profiles:
        user_profiles[user_id] = {
            'Username': username,
            'Дата регистрации': datetime.now().strftime('%d.%m.%Y %H:%M'),
            'Уровень': 'Новичок',
            'Статус': 'Активен',
            'ID': user_id
        }
    text = f"👋 Добро пожаловать, {username}!\nВыбери действие👇"
    await message.answer(text, reply_markup=main_kb)

@dp.message(lambda m: m.text == '🧑‍🎓 Профиль')
async def show_profile(message: Message):
    profile = user_profiles.get(message.from_user.id)
    if not profile:
        await message.answer('Профиль не найден. Отправь /start для регистрации.')
        return
    profile_text = (
        f"🧑‍🎓 <b>Твой профиль</b>\n"
        f"Username: <b>{profile['Username']}</b>\n"
        f"Дата регистрации: <b>{profile['Дата регистрации']}</b>\n"
        f"Уровень: <b>{profile['Уровень']}</b>\n"
        f"Статус: <b>{profile['Статус']}</b>\n"
        f"ID: <code>{profile['ID']}</code>\n"
    )
    await message.answer(profile_text, parse_mode='HTML')

@dp.message(lambda m: m.text == '📱 Приложение')
async def mini_app(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='✨ Открыть приложение', url=MINI_APP_LINK)]
        ]
    )
    await message.answer("Открой приложение по кнопке ниже!", reply_markup=kb)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())





