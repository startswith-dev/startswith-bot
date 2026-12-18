import logging
import asyncio
import os
import io
import tempfile
import whisper
from aiogram import F
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import OpenAI
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


load_dotenv()
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

TOKEN = os.getenv("TOKEN")
ROUTERAI_API_KEY = os.getenv("ROUTERAI_API_KEY")

client = OpenAI(
    base_url="https://routerai.ru/api/v1",
    api_key=ROUTERAI_API_KEY,
)

bot = Bot(token=TOKEN)
dp = Dispatcher()
chat_history = {}
whisper_model = whisper.load_model("base")
whisper.audio.ffmpeg_binary = r"C:\Users\Machcreator\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    name = message.from_user.first_name
    await message.answer(f"Привет, {name}! Я бот StartsWith. Чем могу помочь?")

@dp.message(Command("menu"))
async def cmd_menu(message: types.Message):
    button1 = InlineKeyboardButton(text="Очистить", callback_data="clear")
    button2 = InlineKeyboardButton(text="Помощь", callback_data="help")
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[button1, button2]])
    await message.answer("Выбери действие:", reply_markup=keyboard)

@dp.callback_query()
async def handle_buttons(callback: types.CallbackQuery):
    if callback.data == "clear":
        chat_history[callback.from_user.id] = []
        await callback.message.answer("История очищена.")
    elif callback.data == "help":
        await callback.message.answer(
            "Я бот StartsWith. Умею:\n"
            "— отвечать на вопросы\n"
            "— помнить контекст (30 сообщений)\n"
            "— распознавать голосовые\n"
            "— /clear — очистить историю\n"
            "— /menu — кнопки\n\n"
            "Мой разработчик мог бы сделать больше, но он немного ленивый 😄\n"
            "Однако всё, что угодно, можно внедрить в бота по заказу.")

    await callback.answer()

@dp.message(Command("clear"))
async def cmd_clear(message: types.Message):
    chat_history[message.from_user.id] = []
    await message.answer("История очищена.")

@dp.message(F.voice)
async def voice_message(message: types.Message):
    try:
        file = await bot.get_file(message.voice.file_id)

        with tempfile.NamedTemporaryFile(suffix=".ogg", delete=False) as tmp:
            tmp_path = tmp.name

        await bot.download_file(file.file_path, destination=tmp_path)

        result = whisper_model.transcribe(tmp_path)
        text = result["text"].strip()

        try:
            os.unlink(tmp_path)
        except Exception:
            pass

        if message.from_user.id not in chat_history:
            chat_history[message.from_user.id] = []
        chat_history[message.from_user.id].append({"role": "user", "content": text})

        system_prompt = "Ты — StartsWith, дружелюбный и немного дерзкий AI-ассистент. Отвечай коротко и по делу, без воды."

        completion = client.chat.completions.create(
            model="deepseek/deepseek-v4.1-flash",
            messages=[{"role": "system", "content": system_prompt}] + chat_history[message.from_user.id]
        )
        answer = completion.choices[0].message.content
        await message.answer(answer)
        chat_history[message.from_user.id].append({"role": "assistant", "content": answer})
        chat_history[message.from_user.id] = chat_history[message.from_user.id][-30:]

    except Exception as e:
        logging.error(f"Ошибка голосового: {e}")
        await message.answer("Ошибка распознавания.")

@dp.message()
async def chat(message: types.Message):
    if not message.text:
        return
    try:
        if message.from_user.id not in chat_history:
            chat_history[message.from_user.id] = []
        chat_history[message.from_user.id].append({"role": "user", "content": message.text})

        system_prompt = "Ты — StartsWith, дружелюбный и немного дерзкий AI-ассистент. Отвечай коротко и по делу, без воды."

        completion = client.chat.completions.create(
            model="deepseek/deepseek-v4.1-flash",
            messages=[{"role": "system", "content": system_prompt}] + chat_history[message.from_user.id]
        )
        answer = completion.choices[0].message.content
        await message.answer(answer)
        chat_history[message.from_user.id].append({"role": "assistant", "content": answer})
        chat_history[message.from_user.id] = chat_history[message.from_user.id][-30:]
    except Exception as e:
        logging.error(f"Ошибка: {e}")
        await message.answer("Ошибка связи с нейросетью.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())