import ee

from app.engines.gee.wards import (
    get_ward_for_location
)

from app.engines.feature_engineering import (
    extract_features
)

from app.engines.intelligence.ward_aggregation import (
    get_ward_centroid,
    build_ward_result
)

# =========================================================
# INITIALIZE EARTH ENGINE
# =========================================================

ee.Initialize(
    project="heatshieldai"
)

# =========================================================
# TEST LOCATION
# =========================================================

LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - REAL WARD TEST")
print("==============================")


# =========================================================
# EARTH ENGINE POINT
# =========================================================

point = ee.Geometry.Point(
    [
        LONGITUDE,
        LATITUDE
    ]
)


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


print()
print("Ward:")
print(
    ward.get(
        "ward_name"
    )
)

print(
    "Ward ID:",
    ward.get(
        "ward_id"
    )
)


# =========================================================
# GET CENTROID
# =========================================================

print()
print("Calculating ward centroid...")

centroid = get_ward_centroid(
    geometry
)

print(
    "Centroid:",
    centroid
)


# =========================================================
# CREATE EARTH ENGINE CENTROID
# =========================================================

centroid_point = ee.Geometry.Point(
    [
        centroid[
            "longitude"
        ],
        centroid[
            "latitude"
        ]
    ]
)


# =========================================================
# REAL FEATURE ENGINEERING
# =========================================================

print()
print("Running HeatShieldAI feature engineering...")

features = extract_features(
    centroid_point
)


# =========================================================
# BUILD WARD RESULT
# =========================================================

print()
print("Building ward risk...")

result = build_ward_result(
    ward=ward,
    centroid=centroid,
    features=features
)


# =========================================================
# RESULT
# =========================================================

print()
print("RESULT")
print("------------------------------")

print(
    "Ward:",
    result["ward_name"]
)

print(
    "Ward ID:",
    result["ward_id"]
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

print()

print(
    "Heat Risk:",
    result["heat_risk_score"]
)

print(
    "Heat Risk Level:",
    result["heat_risk_level"]
)

print()

print(
    "Vulnerability:",
    result["vulnerability_score"]
)

print(
    "Vulnerability Level:",
    result["vulnerability_level"]
)

print()

print(
    "Mortality Risk:",
    result["mortality_risk_score"]
)

print(
    "Mortality Risk Level:",
    result["mortality_risk_level"]
)

print()

print(
    "WARD RISK:",
    result["ward_risk_score"]
)

print(
    "WARD RISK LEVEL:",
    result["ward_risk_level"]
)


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")