from app.engines.forecasting.weather_forecast import (
    get_weather_forecast
)

from app.engines.forecasting.heat_forecast import (
    calculate_forecast_heat_metrics_for_days
)

from app.engines.forecasting.heat_risk_forecast import (
    calculate_forecast_heat_risk
)


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - FUTURE HEAT RISK")
print("==============================")


# =========================================================
# WEATHER FORECAST
# =========================================================

print()
print("Fetching 5-day forecast...")


weather_result = get_weather_forecast(
    LATITUDE,
    LONGITUDE,
    forecast_days=5
)


# =========================================================
# HEAT METRICS
# =========================================================

print()
print("Calculating future heat metrics...")


heat_forecast = (
    calculate_forecast_heat_metrics_for_days(
        weather_result["forecast"]
    )
)


# =========================================================
# HEAT RISK
# =========================================================

print()
print("Calculating future heat risk...")


results = calculate_forecast_heat_risk(
    heat_forecast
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
        f"Heat Index: "
        f"{day['heat_index']} °C"
    )

    print(
        f"WBGT: "
        f"{day['wbgt']} °C"
    )

    print(
        f"UTCI: "
        f"{day['utci']} °C"
    )

    print(
        f"Thermal Stress: "
        f"{day['thermal_stress_score']}"
    )

    print(
        f"Future Heat Risk: "
        f"{day['future_heat_risk_score']}"
    )

    print(
        f"Risk Level: "
        f"{day['future_heat_risk_level']}"
    )

    print(
        "------------------------------"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")