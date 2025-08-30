import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
import aiohttp
import random
from config import TOKEN, NASA_API_KEY
import requests
from datetime import datetime, timedelta

bot = Bot(token=TOKEN)
dp = Dispatcher()

def get_random_apod():
    end_date = datetime.now()  # конечная дата - сегодня
    start_date = end_date - timedelta(days=365)
    random_date = start_date + (end_date - start_date) * random.random()
    date_str = random_date.strftime("%Y-%m-%d")

    url = f'https://api.nasa.gov/planetary/apod?api_key={NASA_API_KEY}&date={date_str}'
    response = requests.get(url)
    return response.json()

# Команда /year
@dp.message(Command("year"))
async def ask_year(message: Message):
    await message.answer("Введите год (например, 1991):")

# Обработка любого сообщения с числом
@dp.message(F.text.regexp(r"^\d{1,4}$"))  # только цифры, до 4 знаков
async def get_event(message: Message):
    year = message.text.strip()
    url = f"http://numbersapi.com/{year}/year"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            event = await response.text()

    await message.answer(event)

@dp.message(Command("random_apod"))
async def random_apod(message: Message):
   apod = get_random_apod()
   photo_url = apod['url']
   title = apod['title']
   await message.answer_photo(photo=photo_url, caption=f"{title}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())