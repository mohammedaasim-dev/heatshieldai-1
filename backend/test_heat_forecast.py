from app.engines.forecasting.weather_forecast import (
    get_weather_forecast
)

from app.engines.forecasting.heat_forecast import (
    calculate_forecast_heat_metrics_for_days
)


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - HEAT FORECAST")
print("==============================")


# =========================================================
# GET WEATHER FORECAST
# =========================================================

print()
print("Fetching 5-day weather forecast...")


weather_result = get_weather_forecast(
    LATITUDE,
    LONGITUDE,
    forecast_days=5
)


# =========================================================
# CALCULATE HEAT METRICS
# =========================================================

print()
print("Calculating future heat metrics...")


results = (
    calculate_forecast_heat_metrics_for_days(
        weather_result[
            "forecast"
        ]
    )
)


# =========================================================
# DISPLAY
# =========================================================

print()
print("RESULT")
print("------------------------------")


for day in results:

    print(
        f"Date: {day['date']}"
    )

    print(
        f"Temperature: "
        f"{day['air_temperature']} °C"
    )

    print(
        f"Humidity: "
        f"{day['relative_humidity']} %"
    )

    print(
        f"Wind: "
        f"{day['wind_speed']} m/s"
    )

    print(
        f"Solar radiation: "
        f"{day['solar_radiation']} W/m²"
    )

    print(
        f"Heat Index: "
        f"{day['heat_index']} °C"
    )

    print(
        f"WBGT: "
        f"{day['wbgt']} °C"
    )

    print(
        f"Thermal Stress: "
        f"{day['thermal_stress_score']}"
    )

    print(
        f"Thermal Stress Level: "
        f"{day['thermal_stress_level']}"
    )

    print(
        f"MRT: "
        f"{day['mean_radiant_temperature']} °C"
    )

    print(
        f"UTCI: "
        f"{day['utci']} °C"
    )

    print(
        f"UTCI Level: "
        f"{day['utci_level']}"
    )

    print(
        "------------------------------"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")