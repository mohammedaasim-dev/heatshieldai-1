from shapely.geometry import shape
from shapely.ops import transform


# =========================================================
# NORMALIZE GEOMETRY
# =========================================================

def normalize_geometry(geometry):
    """
    Normalize ward geometry coordinates.

    The Bengaluru ward GeoJSON uses latitude/longitude
    coordinate order, while Shapely expects:

        x = longitude
        y = latitude
    """

    return transform(
        lambda x, y, z=None: (
            y,
            x
        ),
        geometry
    )


# =========================================================
# GET WARD CENTROID
# =========================================================

def get_ward_centroid(
    geometry_data
):
    """
    Calculate the centroid of a ward.
    """

    geometry = shape(
        geometry_data
    )

    geometry = normalize_geometry(
        geometry
    )

    centroid = geometry.centroid

    return {
        "latitude": round(
            centroid.y,
            6
        ),
        "longitude": round(
            centroid.x,
            6
        )
    }


# =========================================================
# CALCULATE WARD RISK
# =========================================================

def calculate_ward_risk(
    heat_risk_score,
    vulnerability_score,
    mortality_risk_score
):
    """
    Calculate final ward-level risk.

    Components:
        Heat Risk       -> 40%
        Vulnerability   -> 30%
        Mortality Risk  -> 30%

    Score:
        0 - 100

    This is a prototype priority index and is NOT
    a probability of mortality.
    """

    heat_risk = max(
        0.0,
        min(
            100.0,
            float(heat_risk_score)
        )
    )

    vulnerability = max(
        0.0,
        min(
            100.0,
            float(vulnerability_score)
        )
    )

    mortality = max(
        0.0,
        min(
            100.0,
            float(mortality_risk_score)
        )
    )

    ward_risk_score = (
        0.40 * heat_risk
        + 0.30 * vulnerability
        + 0.30 * mortality
    )

    ward_risk_score = max(
        0.0,
        min(
            100.0,
            ward_risk_score
        )
    )

    ward_risk_score = round(
        ward_risk_score,
        2
    )

    if ward_risk_score < 25:

        level = "Low"

    elif ward_risk_score < 50:

        level = "Moderate"

    elif ward_risk_score < 75:

        level = "High"

    else:

        level = "Very High"

    return {
        "ward_risk_score":
            ward_risk_score,

        "ward_risk_level":
            level
    }


# =========================================================
# BUILD REAL WARD RESULT
# =========================================================

def build_ward_result(
    ward,
    centroid,
    features
):
    """
    Build a ward result using the REAL
    HeatShieldAI feature-engineering output.

    features comes directly from:

        extract_features()
    """

    # -----------------------------------------------------
    # Extract existing HeatShieldAI scores
    # -----------------------------------------------------

    heat_risk = features[
        "heat_risk_score"
    ]

    vulnerability = features[
        "vulnerability_score"
    ]

    mortality = features[
        "mortality_risk_score"
    ]

    # -----------------------------------------------------
    # Calculate ward risk
    # -----------------------------------------------------

    ward_risk = calculate_ward_risk(
        heat_risk_score=heat_risk,
        vulnerability_score=vulnerability,
        mortality_risk_score=mortality
    )

    # -----------------------------------------------------
    # Return ward result
    # -----------------------------------------------------

    return {

        # Ward information
        "ward_id":
            ward.get(
                "ward_id"
            ),

        "ward_name":
            ward.get(
                "ward_name"
            ),

        "corporation":
            ward.get(
                "Corporation"
            ),

        "zone":
            ward.get(
                "zone_name"
            ),

        # Geographic information
        "centroid":
            centroid,

        # Environmental risk
        "heat_risk_score":
            round(
                float(heat_risk),
                2
            ),

        "heat_risk_level":
            features.get(
                "heat_risk_level"
            ),

        # Human vulnerability
        "vulnerability_score":
            round(
                float(vulnerability),
                2
            ),

        "vulnerability_level":
            features.get(
                "vulnerability_level"
            ),

        # Mortality risk
        "mortality_risk_score":
            round(
                float(mortality),
                2
            ),

        "mortality_risk_level":
            features.get(
                "mortality_risk_level"
            ),

        # Final ward risk
        "ward_risk_score":
            ward_risk[
                "ward_risk_score"
            ],

        "ward_risk_level":
            ward_risk[
                "ward_risk_level"
            ]
    }