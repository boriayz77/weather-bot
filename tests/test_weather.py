import pytest

from text_message.text_message import format_weather
from utils.pydantic import WeatherResponse

# фейковый ответ от API
fake_api_response = {
    "name": "Москва",
    "main": {"temp": 10.5},
    "weather": [{"description": "ясно"}],
    "wind": {"speed": 3.2}
}

def test_pydantic_parsing():
    """
    Проверяем, что Pydantic модель правильно парсит JSON от API.
    """
    model = WeatherResponse(**fake_api_response)
    assert model.name == "Москва"
    assert model.main.temp == 10.5
    assert model.weather[0].description == "ясно"
    assert model.wind.speed == 3.2


def test_format_weather_output():
    """
    Проверяем, что функция format_weather формирует корректный текст.
    """
    model = WeatherResponse(**fake_api_response)
    text = format_weather(model, units="metric")
    assert "Москва" in text
    assert "10.5°C" in text
    assert "Ясно" in text
    assert "3.2 м/с" in text