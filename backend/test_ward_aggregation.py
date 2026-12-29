from app.engines.gee.wards import (
    get_ward_for_location
)

from app.engines.intelligence.ward_aggregation import (
    get_ward_centroid,
    build_ward_result
)


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - WARD RISK")
print("==============================")


# =========================================================
# FIND WARD
# =========================================================

print()
print("Finding ward...")

ward_result = get_ward_for_location(
    LATITUDE,
    LONGITUDE
)

if ward_result is None:

    raise ValueError(
        "No ward found for test location."
    )


ward = ward_result[
    "ward"
]

geometry = ward_result[
    "geometry"
]


# =========================================================
# CENTROID
# =========================================================

centroid = get_ward_centroid(
    geometry
)


# =========================================================
# CURRENT HEATSHIELD VALUES
# =========================================================

heat_risk = 37.96

vulnerability = 68.16

mortality = 42.34


# =========================================================
# BUILD RESULT
# =========================================================

result = build_ward_result(
    ward=ward,
    centroid=centroid,
    heat_risk=heat_risk,
    vulnerability=vulnerability,
    mortality=mortality
)


# =========================================================
# RESULT
# =========================================================

print()
print("RESULT")
print("------------------------------")

print(
    "Ward ID:",
    result["ward_id"]
)

print(
    "Ward:",
    result["ward_name"]
)

print(
    "Corporation:",
    result["corporation"]
)

print(
    "Zone:",
    result["zone"]
)

print(
    "Centroid:",
    result["centroid"]
)

print(
    "Heat Risk:",
    result["heat_risk_score"]
)

print(
    "Vulnerability:",
    result["vulnerability_score"]
)

print(
    "Mortality Risk:",
    result["mortality_risk_score"]
)

print(
    "Ward Risk:",
    result["ward_risk_score"]
)

print(
    "Risk Level:",
    result["ward_risk_level"]
)


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")