from pydantic import BaseModel
from typing import List


class WeatherDescription(BaseModel):
    """
    Информация о погодных условиях.

    Атрибуты:
        description (str): Текстовое описание погоды (например, "ясно", "пасмурно").
    """
    description: str


class MainData(BaseModel):
    """
    Основные данные о погоде.

    Атрибуты:
        temp (float): Температура воздуха в градусах Цельсия (так как мы всегда сохраняем metric).
    """
    temp: float


class WindData(BaseModel):
    """
    Данные о ветре.

    Атрибуты:
        speed (float): Скорость ветра (м/с).
    """
    speed: float


class WeatherResponse(BaseModel):
    """
    Полный ответ OpenWeather API, адаптированный под наш проект.

    Атрибуты:
        name (str): Название города.
        Main (MainData): Основные погодные данные (температура).
        Weather (List[WeatherDescription]): Список погодных условий (берём первый элемент).
        Wind (WindData): Информация о ветре.
    """
    name: str
    main: MainData
    weather: List[WeatherDescription]
    wind: WindData
