import time

CACHE_TTL = 300
weather_cache = {}

def make_cache_key(city: str = None, lat: float = None, lon: float = None) -> str:
    if city:
        return f"city:{city.strip().lower()}"
    if lat is not None and lon is not None:
        return f"coords:{lat:.2f},{lon:.2f}"
    return "unknown"


def get_from_cache(key: str):
    if key in weather_cache:
        data, ts = weather_cache[key]
        if time.time() - ts < CACHE_TTL:
            return data
        else:
            del weather_cache[key]
    return None


def set_to_cache(key: str, data: dict):
    weather_cache[key] = (data, time.time())