# WeatherBot 🌦️

Простой Telegram-бот прогноза погоды.  
По команде выдаёт текущую погоду и краткий прогноз по городу или геолокации.  
Поддерживает кэширование ответов и переключение единиц измерения (°C/°F).  

---

## ⚙️ Архитектура

- **Aiogram 3** — Telegram-бот (обработка команд и сообщений).  
- **aiohttp** — запросы к OpenWeather API.  
- **Pydantic** — строгие модели для ответа API.  
- **In-memory cache** — хранение погоды 5 минут (dict в Python).  
- **FSMContext** — хранение пользовательских настроек (°C/°F).  
- **Тесты (pytest)** — проверка парсинга API и форматирования выдачи.  

---

## 🚀 Запуск локально

1. Клонируйте проект:
   ```bash
   git clone https://github.com/username/weather-bot.git
   cd weather-bot
   
2. Создайте виртуальное окружение:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
3. Установите зависимости:
    ```bash
    pip install -r requirements.txt
4. Добавте в .env BOT_TOKEN=ваш_токен_бота
    ```env
   BOT_TOKEN=ваш_токен_бота
6. Запустите бота:
   ```bash
   python main.py


## 📋 Команды бота

- `/start` — приветственное меню  
- `/weather <город>` — погода по городу  
- отправь 📍 геолокацию — погода по текущему месту  
- `/celsius` — переключение в °C  
- `/fahrenheit` — переключение в °F  
- ❓ если введена неизвестная команда — бот отвечает дружелюбным сообщением  




