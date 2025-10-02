from aiogram.client.session import aiohttp

API_KEY = "390973219c4110f24b49ce8dcfc75358"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


async def fetch_weather_by_city(city: str, units: str = "metric"):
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


async def fetch_weather_by_coords(lat: float, lon: float, units: str = "metric"):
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

