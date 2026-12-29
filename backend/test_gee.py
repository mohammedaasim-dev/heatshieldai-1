import ee
from app.engines.gee.era5 import get_era5_air_temperature
ee.Initialize(project='heatshieldai')

print("GEE connected successfully")

point = ee.Geometry.Point([77.5946, 12.9716])

print(get_era5_air_temperature(point, "2025-07-01"))