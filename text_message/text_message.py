from aiogram import html



def get_start_message() -> str:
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



def convert_units(temp_c: float, units: str) -> float:
    if units == "imperial":  # Fahrenheit
        return round(temp_c * 9 / 5 + 32, 1)
    return round(temp_c, 1)


def format_weather(data: dict, units: str) -> str:
    temp_c = data["main"]["temp"]  # всегда храним °C
    temp = convert_units(temp_c, units)
    desc = data["weather"][0]["description"].capitalize()
    wind = data["wind"]["speed"]
    unit_symbol = "°C" if units == "metric" else "°F"

    return (
        f"🌤 Погода в {data['name']}:\n"
        f"Температура: {temp}{unit_symbol}\n"
        f"Описание: {desc}\n"
        f"Ветер: {wind} м/с"
    )
