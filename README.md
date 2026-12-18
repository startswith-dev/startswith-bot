# StartsWith Bot

AI-ассистент для Telegram с памятью, голосовыми сообщениями и кнопками меню.

## Возможности
- Текстовые ответы через нейросеть DeepSeek
- Память диалога (последние 30 сообщений)
- Распознавание голосовых сообщений (Whisper)
- Команды: `/start`, `/clear`, `/menu`
- Логирование в `bot.log`

## Технологии
Python, aiogram 3, OpenAI SDK, RouterAI, Whisper

## Установка
1. Скопируй `.env.example` в `.env` и вставь свои ключи
2. Установи зависимости: `pip install -r requirements.txt`
3. Запусти: `python startswith_bot.py`