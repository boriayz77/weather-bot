from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from text_message.text_message import format_weather
from api.api_openWeather import fetch_weather_by_city, fetch_weather_by_coords
from utils.pydantic import WeatherResponse
from utils.utils import make_cache_key, get_from_cache, set_to_cache

weather_router = Router()


@weather_router.message(Command("weather"))
async def get_weather_city(message: Message, state: FSMContext)-> None:
    # получаем аргумент города
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("❗ Укажи город: <code>/weather</code> город")
        return

    city = args[1].strip()

    # читаем единицы измерения из state
    data = await state.get_data()
    units = data.get("units", "celsius")
    units_api = "metric" if units == "celsius" else "imperial"

    # проверяем кэш
    cache_key = make_cache_key(city=city)
    cached = get_from_cache(cache_key)
    if cached:
        model = WeatherResponse(**cached)
        await message.answer(format_weather(model, units_api))
        return

    # запрос к API
    weather_data = await fetch_weather_by_city(city)
    if not weather_data or "error" in weather_data:
        await message.answer("🤔 Хм… Не смог найти такой город. Попробуй уточнить название или ввести по-другому\n\nКоманда: <code>/weather</code> город")
        return

    # сохраняем в кэш
    set_to_cache(cache_key, weather_data)
    model = WeatherResponse(**weather_data)
    await message.answer(format_weather(model, units_api))


@weather_router.message(F.location)
async def get_weather_location(message: Message, state: FSMContext)-> None:
    # читаем единицы измерения из state
    data = await state.get_data()
    units = data.get("units", "celsius")
    units_api = "metric" if units == "celsius" else "imperial"

    lat = message.location.latitude
    lon = message.location.longitude

    # проверяем кэш
    cache_key = make_cache_key(lat=lat, lon=lon)
    cached = get_from_cache(cache_key)
    if cached:
        model = WeatherResponse(**cached)
        await message.answer(format_weather(model, units_api))
        return

    # запрос к API
    weather_data = await fetch_weather_by_coords(lat, lon)
    if not weather_data or "error" in weather_data:
        await message.answer("📍 Хм… Не получилось определить погоду по этой точке. Попробуй ещё раз")
        return

    # сохраняем в кэш
    set_to_cache(cache_key, weather_data)
    model = WeatherResponse(**weather_data)
    await message.answer(format_weather(model, units_api))
