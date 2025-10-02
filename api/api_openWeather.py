from aiogram.client.session import aiohttp
from typing import Any


API_KEY = "390973219c4110f24b49ce8dcfc75358"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"



async def fetch_weather_by_city(city: str) -> dict[str, Any]:
    """
    Получает текущую погоду по названию города через OpenWeather API.

    Args:
        city (str): Название города (можно на русском или английском).

    Returns:
        dict[str, Any]: JSON-ответ OpenWeather в метрической системе (°C).
                        Если произошла ошибка (например, 404),
                        вернёт словарь {"error": "..."}.
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru"
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(BASE_URL, params=params) as resp:
            if resp.status != 200:
                return {"error": f"API error {resp.status}"}
            return await resp.json()


async def fetch_weather_by_coords(lat: float, lon: float) -> dict[str, Any]:
    """
    Получает текущую погоду по координатам (широта/долгота) через OpenWeather API.

    Args:
        lat (float): Географическая широта (например, 55.75 для Москвы).
        lon (float): Географическая долгота (например, 37.61 для Москвы).

    Returns:
        dict[str, Any]: JSON-ответ OpenWeather в метрической системе (°C).
                        Если произошла ошибка (например, 404),
                        вернёт словарь {"error": "..."}.
    """
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru"
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(BASE_URL, params=params) as resp:
            if resp.status != 200:
                return {"error": f"API error {resp.status}"}
            return await resp.json()


