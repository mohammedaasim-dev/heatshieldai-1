from app.engines.physics.utci import (
    calculate_utci
)


print()
print("==============================")
print("HEATSHIELD AI - UTCI TEST")
print("==============================")


# -------------------------------------------------
# Bengaluru-like daytime conditions
# -------------------------------------------------

air_temperature = 28.0
relative_humidity = 51.0
wind_speed = 5.63

# Temporary MRT estimate for testing.
#
# We will calculate this automatically from
# solar radiation after the UTCI test passes.

mean_radiant_temperature = 38.0


print()
print("INPUT")
print("------------------------------")

print(
    f"Air Temperature: {air_temperature} °C"
)

print(
    f"Relative Humidity: {relative_humidity} %"
)

print(
    f"Wind Speed: {wind_speed} m/s"
)

print(
    f"Mean Radiant Temperature: "
    f"{mean_radiant_temperature} °C"
)


# -------------------------------------------------
# UTCI
# -------------------------------------------------

result = calculate_utci(
    air_temperature=air_temperature,
    mean_radiant_temperature=
        mean_radiant_temperature,
    wind_speed=wind_speed,
    relative_humidity=
        relative_humidity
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