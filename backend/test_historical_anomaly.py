import ee

from app.engines.gee.era5 import (
    get_era5_historical_average_temperature
)


ee.Initialize(
    project="heatshieldai"
)


point = ee.Geometry.Point([
    77.59369,
    12.97194
])


average_temperature = (
    get_era5_historical_average_temperature(
        point,
        "2026-09-09",
        years=5
    )
)


print(
    "Historical average temperature:",
    average_temperature,
    "°C"
)