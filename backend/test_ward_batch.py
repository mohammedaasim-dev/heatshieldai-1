import ee

from app.engines.gee.wards import (
    get_all_wards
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
# CONFIGURATION
# =========================================================

MAX_WARDS = 3


print()
print("==============================")
print("HEATSHIELD AI - WARD BATCH")
print("==============================")


# =========================================================
# LOAD WARDS
# =========================================================

print()
print("Loading wards...")

wards = get_all_wards()

print(
    "Total wards:",
    len(wards)
)

print(
    "Testing:",
    min(
        MAX_WARDS,
        len(wards)
    )
)


# =========================================================
# PROCESS WARDS
# =========================================================

results = []

successful = 0
failed = 0


for index, feature in enumerate(
    wards[:MAX_WARDS],
    start=1
):

    print()
    print("------------------------------")
    print(
        f"Processing ward {index}/{min(MAX_WARDS, len(wards))}"
    )


    # -----------------------------------------------------
    # Ward properties
    # -----------------------------------------------------

    ward = feature.get(
        "properties",
        {}
    )

    geometry = feature.get(
        "geometry"
    )


    ward_name = ward.get(
        "ward_name",
        "Unknown"
    )

    ward_id = ward.get(
        "ward_id",
        "Unknown"
    )


    print(
        "Ward:",
        ward_name
    )

    print(
        "Ward ID:",
        ward_id
    )


    try:

        # -------------------------------------------------
        # Centroid
        # -------------------------------------------------

        centroid = get_ward_centroid(
            geometry
        )

        print(
            "Centroid:",
            centroid
        )


        # -------------------------------------------------
        # Earth Engine point
        # -------------------------------------------------

        point = ee.Geometry.Point(
            [
                centroid[
                    "longitude"
                ],
                centroid[
                    "latitude"
                ]
            ]
        )


        # -------------------------------------------------
        # Real HeatShieldAI pipeline
        # -------------------------------------------------

        print(
            "Running feature engineering..."
        )

        features = extract_features(
            point
        )


        # -------------------------------------------------
        # Build result
        # -------------------------------------------------

        result = build_ward_result(
            ward=ward,
            centroid=centroid,
            features=features
        )


        results.append(
            result
        )

        successful += 1


        print()
        print(
            "Ward Risk:",
            result[
                "ward_risk_score"
            ]
        )

        print(
            "Risk Level:",
            result[
                "ward_risk_level"
            ]
        )


    except Exception as error:

        failed += 1

        print(
            "ERROR:",
            repr(error)
        )


# =========================================================
# SUMMARY
# =========================================================

print()
print("==============================")
print("BATCH SUMMARY")
print("==============================")

print(
    "Successful:",
    successful
)

print(
    "Failed:",
    failed
)

print(
    "Total processed:",
    successful + failed
)


# =========================================================
# RESULTS
# =========================================================

print()
print("WARD RESULTS")
print("------------------------------")


for result in results:

    print(
        result["ward_id"],
        "|",
        result["ward_name"],
        "|",
        result["ward_risk_score"],
        "|",
        result["ward_risk_level"]
    )


print()
print("==============================")
print("TEST COMPLETED")
print("==============================")
