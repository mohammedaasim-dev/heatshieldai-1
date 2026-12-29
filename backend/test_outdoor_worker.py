from app.engines.intelligence.outdoor_worker import (
    calculate_outdoor_worker_exposure
)


# =========================================================
# TEST INPUT
# =========================================================

air_temperature = 28.0
heat_index = 28.54
wbgt = 24.51
solar_radiation = 898.0
wind_speed = 5.63


# =========================================================
# HEADER
# =========================================================

print()
print("==============================")
print("HEATSHIELD AI - OUTDOOR WORKER")
print("==============================")


print()
print("INPUT")
print("------------------------------")

print(
    "Air temperature:",
    air_temperature,
    "°C"
)

print(
    "Heat index:",
    heat_index,
    "°C"
)

print(
    "WBGT:",
    wbgt,
    "°C"
)

print(
    "Solar radiation:",
    solar_radiation,
    "W/m²"
)

print(
    "Wind speed:",
    wind_speed,
    "m/s"
)


# =========================================================
# CALCULATE
# =========================================================

result = calculate_outdoor_worker_exposure(
    air_temperature=air_temperature,
    heat_index=heat_index,
    wbgt=wbgt,
    solar_radiation=solar_radiation,
    wind_speed=wind_speed
)


# =========================================================
# RESULT
# =========================================================

print()
print("RESULT")
print("------------------------------")

for key, value in result.items():

    print(
        f"{key}: {value}"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")