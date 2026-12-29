import requests

from app.cache import (
    get_cache,
    set_cache,
)


OPEN_METEO_URL = (
    "https://api.open-meteo.com/v1/forecast"
)
FORECAST_CACHE_TTL = 10 * 60


# =========================================================
# CONFIGURATION
# =========================================================

DEFAULT_FORECAST_DAYS = 5


# =========================================================
# GET WEATHER FORECAST
# =========================================================

def get_weather_forecast(
    latitude,
    longitude,
    forecast_days=DEFAULT_FORECAST_DAYS
):
    """
    Get daily and hourly weather forecast
    for a location.

    Supported forecast periods:
        3 days
        5 days

    Daily data:
        - maximum temperature
        - minimum temperature
        - mean temperature
        - relative humidity
        - dew point
        - wind speed
        - wind direction
        - precipitation
        - weather code
        - solar radiation

    Hourly data:
        - temperature
        - relative humidity
        - dew point
        - wind speed
        - wind direction
        - precipitation
        - weather code
        - solar radiation
    """

    # -----------------------------------------------------
    # Validate forecast days
    # -----------------------------------------------------

    forecast_days = int(
        forecast_days
    )

    if forecast_days not in [3, 5]:

        raise ValueError(
            "forecast_days must be either 3 or 5."
        )

    cache_key = (
        f"weather_forecast:"
        f"{round(float(latitude), 6)}:"
        f"{round(float(longitude), 6)}:"
        f"{forecast_days}"
    )
    cached_forecast = get_cache(cache_key)

    if cached_forecast is not None:
        return cached_forecast

    # -----------------------------------------------------
    # API parameters
    # -----------------------------------------------------

    params = {

        "latitude":
            latitude,

        "longitude":
            longitude,

        "forecast_days":
            forecast_days,

        "temperature_unit":
            "celsius",

        "wind_speed_unit":
            "ms",

        "precipitation_unit":
            "mm",

        "timezone":
            "auto",

        # -------------------------------------------------
        # DAILY
        # -------------------------------------------------

        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "temperature_2m_mean,"
            "relative_humidity_2m_mean,"
            "dew_point_2m_mean,"
            "wind_speed_10m_max,"
            "wind_direction_10m_dominant,"
            "precipitation_sum,"
            "weather_code,"
            "shortwave_radiation_sum"
        ),

        # -------------------------------------------------
        # HOURLY
        # -------------------------------------------------

        "hourly": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "dew_point_2m,"
            "wind_speed_10m,"
            "wind_direction_10m,"
            "precipitation,"
            "weather_code,"
            "shortwave_radiation"
        )
    }

    # -----------------------------------------------------
    # Request
    # -----------------------------------------------------

    for attempt in range(2):
        try:
            response = requests.get(
                OPEN_METEO_URL,
                params=params,
                timeout=(5, 20)
            )
            response.raise_for_status()
            break
        except (requests.Timeout, requests.ConnectionError):
            if attempt == 1:
                raise

    data = response.json()

    # -----------------------------------------------------
    # Validate response
    # -----------------------------------------------------

    if "daily" not in data:

        raise ValueError(
            "Daily forecast data was not returned "
            "by Open-Meteo."
        )

    if "hourly" not in data:

        raise ValueError(
            "Hourly forecast data was not returned "
            "by Open-Meteo."
        )

    daily = data["daily"]
    hourly = data["hourly"]

    # =====================================================
    # BUILD DAILY FORECAST
    # =====================================================

    dates = daily["time"]

    forecast = []

    for index, date in enumerate(dates):

        forecast.append({

            "date":
                date,

            "air_temperature_max":
                round(
                    daily[
                        "temperature_2m_max"
                    ][index],
                    2
                ),

            "air_temperature_min":
                round(
                    daily[
                        "temperature_2m_min"
                    ][index],
                    2
                ),

            "air_temperature_mean":
                round(
                    daily[
                        "temperature_2m_mean"
                    ][index],
                    2
                ),

            "relative_humidity":
                round(
                    daily[
                        "relative_humidity_2m_mean"
                    ][index],
                    2
                ),

            "dew_point":
                round(
                    daily[
                        "dew_point_2m_mean"
                    ][index],
                    2
                ),

            "wind_speed":
                round(
                    daily[
                        "wind_speed_10m_max"
                    ][index],
                    2
                ),

            "wind_direction":
                round(
                    daily[
                        "wind_direction_10m_dominant"
                    ][index],
                    0
                ),

            "total_precipitation":
                round(
                    daily[
                        "precipitation_sum"
                    ][index],
                    2
                ),

            "weather_code":
                daily[
                    "weather_code"
                ][index],

            "solar_radiation":
                round(
                    daily[
                        "shortwave_radiation_sum"
                    ][index],
                    2
                )
        })

    # =====================================================
    # BUILD HOURLY FORECAST
    # =====================================================

    hourly_times = hourly["time"]

    hourly_forecast = []

    for index, timestamp in enumerate(
        hourly_times
    ):

        hourly_forecast.append({

            "time":
                timestamp,

            "air_temperature":
                round(
                    hourly[
                        "temperature_2m"
                    ][index],
                    2
                ),

            "relative_humidity":
                round(
                    hourly[
                        "relative_humidity_2m"
                    ][index],
                    2
                ),

            "dew_point":
                round(
                    hourly[
                        "dew_point_2m"
                    ][index],
                    2
                ),

            "wind_speed":
                round(
                    hourly[
                        "wind_speed_10m"
                    ][index],
                    2
                ),

            "wind_direction":
                round(
                    hourly[
                        "wind_direction_10m"
                    ][index],
                    0
                ),

            "precipitation":
                round(
                    hourly[
                        "precipitation"
                    ][index],
                    2
                ),

            "weather_code":
                hourly[
                    "weather_code"
                ][index],

            "solar_radiation":
                round(
                    hourly[
                        "shortwave_radiation"
                    ][index],
                    2
                )
        })

    # =====================================================
    # FINAL RESPONSE
    # =====================================================

    result = {

        "latitude":
            latitude,

        "longitude":
            longitude,

        "forecast_days":
            forecast_days,

        "timezone":
            data.get(
                "timezone"
            ),

        "forecast":
            forecast,

        "hourly_forecast":
            hourly_forecast
    }

    set_cache(
        cache_key,
        result,
        FORECAST_CACHE_TTL
    )

    return result