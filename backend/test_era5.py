import ee

from app.engines.gee.era5 import (
    get_era5_weather_features
)


PROJECT_ID = "heatshieldai"

LATITUDE = 12.97194
LONGITUDE = 77.59369

DATE = "2025-01-01"


ee.Initialize(
    project=PROJECT_ID
)


point = ee.Geometry.Point([
    LONGITUDE,
    LATITUDE
])


print()
print("==============================")
print("HEATSHIELD AI - ERA5 TEST")
print("==============================")

print()
print(f"Location: {LATITUDE}, {LONGITUDE}")
print(f"Date: {DATE}")

print()
print("Fetching ERA5 data...")

weather = get_era5_weather_features(
    point,
    DATE
)

print()
print("RESULT")
print("------------------------------")

for key, value in weather.items():

    print(
        f"{key}: {value}"
    )

print()
print("==============================")
print("TEST COMPLETED")
print("==============================")