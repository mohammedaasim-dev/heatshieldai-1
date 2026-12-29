import ee

from app.engines.gee.demographics import (
    get_age_sex_bands,
    get_demographic_values,
)


PROJECT_ID = "heatshieldai"

LATITUDE = 12.97194
LONGITUDE = 77.59369

YEAR = 2020


ee.Initialize(
    project=PROJECT_ID
)


point = ee.Geometry.Point([
    LONGITUDE,
    LATITUDE
])


print()
print("==============================")
print("HEATSHIELD AI - DEMOGRAPHICS")
print("==============================")


print()
print("Location:")
print(
    LATITUDE,
    LONGITUDE
)


print()
print("Year:")
print(YEAR)


# =========================================================
# BANDS
# =========================================================

print()
print("Available age/sex bands:")
print("------------------------------")


bands = get_age_sex_bands(
    point,
    YEAR
)


for band in bands:
    print(band)


# =========================================================
# VALUES
# =========================================================

print()
print("Demographic values:")
print("------------------------------")


values = get_demographic_values(
    point,
    YEAR
)


for key, value in values.items():
    print(
        f"{key}: {value}"
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")