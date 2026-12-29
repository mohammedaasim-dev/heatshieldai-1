from app.engines.forecasting.weather_forecast import (
    get_weather_forecast
)


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - WEATHER FORECAST")
print("==============================")


print()
print("Location:")
print(
    LATITUDE,
    LONGITUDE
)


print()
print("Fetching 5-day forecast...")


result = get_weather_forecast(
    LATITUDE,
    LONGITUDE,
    forecast_days=5
)


print()
print("RESULT")
print("------------------------------")


print(
    "Forecast days:",
    result["forecast_days"]
)

print(
    "Timezone:",
    result["timezone"]
)


print()

for day in result["forecast"]:

    print(
        f"Date: {day['date']}"
    )

    print(
        f"Temperature: "
        f"{day['air_temperature_min']} - "
        f"{day['air_temperature_max']} °C"
    )

    print(
        f"Mean temperature: "
        f"{day['air_temperature_mean']} °C"
    )

    print(
        f"Humidity: "
        f"{day['relative_humidity']} %"
    )

    print(
        f"Dew point: "
        f"{day['dew_point']} °C"
    )

    print(
        f"Wind speed: "
        f"{day['wind_speed']} m/s"
    )

    print(
        f"Precipitation: "
        f"{day['total_precipitation']} mm"
    )

    print(
        f"Solar radiation: "
        f"{day['solar_radiation']}"
    )

    print(
        f"Weather code: "
        f"{day['weather_code']}"
    )

    print(
        "------------------------------"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")