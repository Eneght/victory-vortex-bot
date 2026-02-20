import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile

# --- НАСТРОЙКИ ---
API_TOKEN = '7966220650:AAEYieBhsB2iaU7BP3gdIoF6i9id7LCzWeQ' # Вставьте ваш токен
CLUB_TAG = '#C9URP9CQ'               # Тег вашего клуба
PHOTO_NAME = 'ава.jpg'           # Имя фото в папке с кодом
# -----------------

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Ответ на команду /start
@dp.message(Command("start"))
async def start_command(message: types.Message):
    # Бот ищет фото в той же папке, где лежит этот файл .py
    photo = FSInputFile(PHOTO_NAME)
    
    text = (
        "Здравствуйте! Это бот Victory Vortex! 🌪\n\n"
        "Чтобы бот выдал вам тег клуба, напишите количество ваших общих кубков. "
        "Добро пожаловать!"
    )
    
    try:
        await message.answer_photo(photo=photo, caption=text)
    except Exception as e:
        # Если фото не найдено в папке, отправится только текст
        await message.answer(text)
        print(f"Ошибка: убедитесь, что файл {PHOTO_NAME} лежит в папке с кодом!")

# Проверка количества кубков
@dp.message()
async def check_trophies(message: types.Message):
    if not message.text:
        return

    # Чистим текст от пробелов и точек
    clean_text = message.text.replace(' ', '').replace('.', '').replace(',', '')
    
    if clean_text.isdigit():
        val = int(clean_text)
        
        if val >= 10001:
            await message.answer(f"Ваш результат подходит! ✅\nВот тег нашего клуба: {CLUB_TAG}\n(Нажмите на тег, чтобы скопировать)")
        else:
            await message.answer("К сожалению, 10.000 кубков или ниже недостаточно. Поднажмите! 💪")
    else:
        await message.answer("Пожалуйста, введите количество кубков числом (например: 15000).")

async def main():
    print("Бот запущен! Окно PyCharm должно быть открыто.")
    await dp.start_polling(bot)

if name == 'main':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Бот выключен")