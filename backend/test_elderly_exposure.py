import ee


from app.engines.gee.demographics import (
    get_demographic_values,
)


from app.engines.gee.population import (
    get_population,
)


from app.engines.intelligence.vulnerability import (
    calculate_elderly_exposure,
)


# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ID = "heatshieldai"

LATITUDE = 12.97194
LONGITUDE = 77.59369

YEAR = 2020


# =========================================================
# EARTH ENGINE
# =========================================================

ee.Initialize(
    project=PROJECT_ID
)


point = ee.Geometry.Point([
    LONGITUDE,
    LATITUDE
])


# =========================================================
# HEADER
# =========================================================

print()
print("==============================")
print("HEATSHIELD AI - ELDERLY EXPOSURE")
print("==============================")


print()
print("Location:")
print(
    LATITUDE,
    LONGITUDE
)


print()
print("Population year:")
print(YEAR)


# =========================================================
# POPULATION
# =========================================================

print()
print("Fetching population...")


population = get_population(
    point,
    YEAR
)


print(
    "Total population:",
    population
)


# =========================================================
# DEMOGRAPHICS
# =========================================================

print()
print("Fetching demographic data...")


demographic_values = (
    get_demographic_values(
        point,
        YEAR
    )
)


# =========================================================
# ELDERLY EXPOSURE
# =========================================================

print()
print("Calculating elderly exposure...")


result = calculate_elderly_exposure(
    demographic_values=
        demographic_values,

    total_population=
        population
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