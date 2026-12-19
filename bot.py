
import os
import asyncio
from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
    FSInputFile
)

TOKEN = os.getenv("8853226830:AAHDbtaj30MPQRotnaQ9BRCdaT7Bii4-o1Q")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Временное хранение выбранного языка
user_languages = {}

# Выбор языка
def language_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="🇷🇺 Русский",
            callback_data="lang_ru"
        )],
        [InlineKeyboardButton(
            text="🇺🇿 O'zbekcha",
            callback_data="lang_uz"
        )],
        [InlineKeyboardButton(
            text="🇬🇧 English",
            callback_data="lang_en"
        )]
    ])

# Тексты на трёх языках
texts = {
    "ru": (
        "🔥 SELL UPP — PUBG MOBILE\n\n"
        "🎮 Добро пожаловать в SELL UPP!\n"
        "🛒 Покупайте PUBG аккаунты быстро и удобно.\n"
        "💎 Большой выбор аккаунтов!"
    ),
    "uz": (
        "🔥 SELL UPP — PUBG MOBILE\n\n"
        "🎮 SELL UPP ga xush kelibsiz!\n"
        "🛒 PUBG akkauntlarini tez va qulay sotib oling.\n"
        "💎 Akkauntlarning katta tanlovi!"
    ),
    "en": (
        "🔥 SELL UPP — PUBG MOBILE\n\n"
        "🎮 Welcome to SELL UPP!\n"
        "🛒 Buy PUBG accounts quickly and easily.\n"
        "💎 A wide selection of accounts!"
    )
}

button_text = {
    "ru": "🚀 Войти в приложение",
    "uz": "🚀 Ilovaga kirish",
    "en": "🚀 Open the app"
}

APP_URL = "https://t.me/selluppbot/akksavdobot"

# Кнопка Mini App
def app_keyboard(lang):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text=button_text[lang],
            web_app=WebAppInfo(url=APP_URL)
        )]
    ])

# Команда START
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🌍 Выберите язык / Tilni tanlang / Choose language:",
        reply_markup=language_keyboard()
    )

# Обработка выбора языка
@dp.callback_query(F.data.startswith("lang_"))
async def choose_language(callback: CallbackQuery):
    lang = callback.data.replace("lang_", "")

    if lang not in texts:
        await callback.answer("Unknown language")
        return

    user_languages[callback.from_user.id] = lang

    await callback.answer("✅")

    banner = Path("banner.jpg")

    if banner.exists():
        await callback.message.answer_photo(
            photo=FSInputFile(banner),
            caption=texts[lang],
            reply_markup=app_keyboard(lang)
        )
    else:
        await callback.message.answer(
            texts[lang],
            reply_markup=app_keyboard(lang)
        )

async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured!")

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
