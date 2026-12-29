import requests

from app.cache import (
    get_cache,
    set_cache,
)


OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

LIVE_WEATHER_CACHE_TTL = 10 * 60


def get_live_weather(
    latitude,
    longitude
):
    """
    Get current weather conditions for a location.

    Includes:
    - Temperature
    - Humidity
    - Dew point
    - Wind
    - Precipitation
    - Weather code
    - Shortwave solar radiation

    If Open-Meteo temporarily fails, use a recent
    cached weather response when available.
    """

    # -----------------------------------------------------
    # CACHE KEY
    # -----------------------------------------------------

    latitude_key = round(
        float(latitude),
        4
    )

    longitude_key = round(
        float(longitude),
        4
    )

    cache_key = (
        f"live_weather:"
        f"{latitude_key}:"
        f"{longitude_key}"
    )
    cached_weather = get_cache(cache_key)

    if cached_weather is not None:
        return cached_weather

    # -----------------------------------------------------
    # REQUEST PARAMETERS
    # -----------------------------------------------------

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "dew_point_2m,"
            "precipitation,"
            "wind_speed_10m,"
            "wind_direction_10m,"
            "weather_code,"
            "shortwave_radiation"
        ),

        "wind_speed_unit": "ms",
        "temperature_unit": "celsius",
        "timezone": "auto",
    }

    # -----------------------------------------------------
    # LIVE API REQUEST
    # -----------------------------------------------------

    last_error = None

    for attempt in range(2):
        try:
            response = requests.get(
                OPEN_METEO_URL,
                params=params,
                timeout=(5, 20)
            )
            response.raise_for_status()

            data = response.json()
            current = data["current"]

            weather = {
                "air_temperature": round(
                    current["temperature_2m"],
                    2
                ),
                "relative_humidity": round(
                    current["relative_humidity_2m"],
                    2
                ),
                "dew_point": round(
                    current["dew_point_2m"],
                    2
                ),
                "wind_speed": round(
                    current["wind_speed_10m"],
                    2
                ),
                "wind_direction": round(
                    current["wind_direction_10m"],
                    0
                ),
                "total_precipitation": round(
                    current["precipitation"],
                    2
                ),
                "weather_code": current["weather_code"],
                "solar_radiation": round(
                    current["shortwave_radiation"],
                    2
                ),
                "weather_time": current["time"]
            }

            set_cache(
                cache_key,
                weather,
                LIVE_WEATHER_CACHE_TTL
            )

            return weather

        except (
            requests.Timeout,
            requests.ConnectionError
        ) as error:
            last_error = error

            if attempt == 0:
                continue

        except (
            requests.RequestException,
            KeyError,
            TypeError,
            ValueError
        ) as error:
            last_error = error
            break

    print(
        f"[LIVE WEATHER ERROR] {last_error}"
    )

    cached_weather = get_cache(
        cache_key
    )

    if cached_weather is not None:
        print(
            f"[LIVE WEATHER CACHE FALLBACK] "
            f"{cache_key}"
        )
        return cached_weather

    raise RuntimeError(
        "Current weather is unavailable and no cached data exists."
    ) from last_error