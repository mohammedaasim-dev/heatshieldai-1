import ee

from app.engines.gee.landsat import (
    get_surface_temperature,
    get_ndvi,
    get_land_cover,
    get_nearby_vegetation_temperature,
)


# Initialize Earth Engine
ee.Initialize(
    project="heatshieldai"
)


# Bangalore
point = ee.Geometry.Point([
    77.5946,
    12.9716
])


# Date
date = "2026-08-29"


print("\n==============================")
print("HEATSHIELD AI - LANDSAT TEST")
print("==============================")


# ---------------------------------------------------------
# Surface Temperature
# ---------------------------------------------------------

print("\n1. Surface Temperature")

surface_temperature = get_surface_temperature(
    point,
    date
)

print(
    "RESULT:",
    surface_temperature,
    "°C"
)


# ---------------------------------------------------------
# NDVI
# ---------------------------------------------------------

print("\n2. NDVI")

ndvi = get_ndvi(
    point,
    date
)

print(
    "RESULT:",
    ndvi
)


# ---------------------------------------------------------
# Land Cover
# ---------------------------------------------------------

print("\n3. Land Cover")

land_cover = get_land_cover(
    point
)

print(
    "RESULT:",
    land_cover
)


# ---------------------------------------------------------
# Vegetation Temperature
# ---------------------------------------------------------

print("\n4. Vegetation Temperature")

vegetation_temperature = (
    get_nearby_vegetation_temperature(
        point,
        date
    )
)

print(
    "RESULT:",
    vegetation_temperature,
    "°C"
)


# ---------------------------------------------------------
# Final
# ---------------------------------------------------------

print("\n==============================")
print("FINAL RESULT")
print("==============================")

print(
    "Surface Temperature:",
    surface_temperature,
    "°C"
)

print(
    "NDVI:",
    ndvi
)

print(
    "Land Cover:",
    land_cover
)

print(
    "Vegetation Temperature:",
    vegetation_temperature,
    "°C"
)

print("==============================")