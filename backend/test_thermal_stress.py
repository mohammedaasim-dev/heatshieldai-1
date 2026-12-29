from app.engines.physics.thermal_stress import (
    calculate_thermal_stress
)


print()
print("==============================")
print("HEATSHIELD AI - THERMAL STRESS")
print("==============================")


result = calculate_thermal_stress(
    air_temperature=27.6,
    relative_humidity=53,
    wind_speed=5.51,
    solar_radiation=941.0,
    heat_index=29.0
)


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