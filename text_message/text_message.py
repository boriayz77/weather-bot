from aiogram import html

from utils.pydantic import WeatherResponse


def get_start_message() -> str:
    """
        Сообщение для /start
        """
    return (
        "👋 Привет! Я бот прогноза погоды.\n\n"
        "Я могу подсказать текущую погоду и краткий прогноз:\n"
        f"• <code>/weather</code>  {html.quote("<город>")}– узнать погоду по городу\n"
        "• Отправь 📍 геолокацию – погода по координатам\n\n"
        "Настройки единиц измерения:\n"
        "• /celsius – показывать в °C\n"
        "• /fahrenheit – показывать в °F\n\n"
        "Попробуй прямо сейчас! 😉"
    )

def get_unknown_command_message() -> str:
    """
    Сообщение для непонятной команды или текста.
    """
    return (
        "🤖 Я пока не знаю такую команду.\n\n"
        "Попробуй вот так:\n"
        f"• <code>/weather</code> {html.quote("<город>")} – узнать погоду\n"
        "• Отправь 📍 геолокацию – погода по координатам\n\n"
        "Ещё есть настройки:\n"
        "• /celsius – показывать в °C\n"
        "• /fahrenheit – показывать в °F"
    )


def convert_units(temp_c: float, units: str) -> float:
    """
    Конвертирует температуру в нужные единицы.
    """
    if units == "imperial":  # в °F
        return round(temp_c * 9 / 5 + 32, 1)
    return round(temp_c, 1)


def format_weather(model: WeatherResponse, units: str) -> str:
    """
    Формирует красивый текст прогноза для пользователя.

    Args:
        model (WeatherResponse): распарсенный ответ API.
        units (str): "metric" или "imperial".

    Returns:
        str: готовое сообщение для отправки в Telegram.
    """
    temp_c = model.main.temp  # в API и кэше всегда °C
    temp = convert_units(temp_c, units)
    unit_symbol = "°C" if units == "metric" else "°F"

    return (
        f"🌤 Погода в {model.name}:\n"
        f"Температура: {temp}{unit_symbol}\n"
        f"Описание: {model.weather[0].description.capitalize()}\n"
        f"Ветер: {model.wind.speed} м/с"
    )
