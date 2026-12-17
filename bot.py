
import asyncio
import json
import os
import random

from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton


# =====================================
# 1. НАСТРОЙКИ
# =====================================

TOKEN = os.getenv("BOT_TOKEN")

CONTENT_DIR = Path(__file__).parent / "content"

CONTENT_FILES = {
    "📜 Цитаты": "quotes.json",
    "🎭 Шутки": "jokes.json",
    "🧠 Факты": "facts.json",
    "💀 Неприятные факты": "unpleasant_facts.json"
}


# =====================================
# 2. ЗАГРУЗКА КОНТЕНТА
# =====================================

def load_content():
    content = {}

    for category, filename in CONTENT_FILES.items():
        file_path = CONTENT_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Не найден файл: {file_path}"
            )

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

        except json.JSONDecodeError as error:
            raise ValueError(
                f"Ошибка в файле {filename}: "
                f"проверь JSON. Строка {error.lineno}."
            )

        if not isinstance(data, list):
            raise ValueError(
                f"Файл {filename} должен содержать список текстов."
            )

        if not data:
            raise ValueError(
                f"Файл {filename} пуст."
            )

        if not all(isinstance(item, str) and item.strip() for item in data):
            raise ValueError(
                f"В файле {filename} есть пустые или неправильные элементы."
            )

        content[category] = data

        print(f"Загружено: {category} — {len(data)} текстов")

    return content


# =====================================
# 3. КЛАВИАТУРА
# =====================================

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📜 Цитаты"),
            KeyboardButton(text="🎭 Шутки")
        ],
        [
            KeyboardButton(text="🧠 Факты"),
            KeyboardButton(text="💀 Неприятные факты")
        ]
    ],
    resize_keyboard=True
)


# =====================================
# 4. СОЗДАНИЕ БОТА
# =====================================

dp = Dispatcher()

# Здесь храним последние выданные тексты.
# У каждого пользователя и каждой категории
# своя отдельная история.

last_content = {}


# =====================================
# 5. КОМАНДА /START
# =====================================

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🔮 Добро пожаловать к Оракулу.\n\n"
        "Выбери категорию, и я открою тебе кое-что интересное.",
        reply_markup=keyboard
    )


# =====================================
# 6. ВЫДАЧА КОНТЕНТА
# =====================================

@dp.message(F.text.in_(CONTENT_FILES.keys()))
async def give_content(message: Message):
    category = message.text
    user_id = message.from_user.id

    # Уникальная пара: пользователь + категория
    key = (user_id, category)

    # Получаем список текстов нужной категории
    options = CONTENT[category]

    # Узнаём, что выдавали в прошлый раз
    previous = last_content.get(key)

    # Исключаем предыдущий текст
    available = [
        item for item in options
        if item != previous
    ]

    # Если вариантов не осталось, возвращаем всю базу
    if not available:
        available = options

    # Случайный выбор
    result = random.choice(available)

    # Запоминаем выданный текст
    last_content[key] = result

    await message.answer(result)


# =====================================
# 7. ЗАПУСК ПРОГРАММЫ
# =====================================

async def main():
    if not TOKEN:
        raise ValueError(
            "Не найден токен BOT_TOKEN. "
            "Проверь переменную окружения."
        )

    global CONTENT
    CONTENT = load_content()

    print("Оракул запускается...")

    async with Bot(token=TOKEN) as bot:
        await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except (ValueError, FileNotFoundError) as error:
        print(f"Ошибка запуска: {error}")

    except KeyboardInterrupt:
        print("Оракул остановлен.")
