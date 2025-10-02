import time
from typing import Any

# Время жизни кэша (в секундах)
CACHE_TTL = 300  # 5 минут
# Сам кэш: словарь {ключ: (данные, timestamp)}
weather_cache = {}


def make_cache_key(city: str = None, lat: float = None, lon: float = None) -> str:
    """
    Формирует уникальный ключ для кэша погоды.

    Args:
        city (str, optional): Название города.
        lat (float, optional): Широта.
        lon (float, optional): Долгота.

    Returns:
        str: Строка вида "city:moscow" или "coords:55.75,37.61".
    """
    if city:
        return f"city:{city.strip().lower()}"
    if lat is not None and lon is not None:
        # округляем до 2 знаков, чтобы ключи не плодились от лишних цифр
        return f"coords:{lat:.2f},{lon:.2f}"
    return "unknown"


def get_from_cache(key: str) -> dict[str, Any] | None:
    """
    Получает данные из кэша по ключу.

    Args:
        key (str): Ключ кэша.

    Returns:
        dict[str, Any] | None: Данные из кэша, если они актуальны (меньше CACHE_TTL).
                               None, если данных нет или они устарели.
    """
    if key in weather_cache:
        data, ts = weather_cache[key]
        if time.time() - ts < CACHE_TTL:
            return data
        else:
            # Удаляем устаревший элемент
            del weather_cache[key]
    return None


def set_to_cache(key: str, data: dict[str, Any]) -> None:
    """
    Сохраняет данные в кэш.

    Args:
        key (str): Ключ (город или координаты).
        data (dict[str, Any]): Ответ от API (всегда в °C).
    """
    weather_cache[key] = (data, time.time())
