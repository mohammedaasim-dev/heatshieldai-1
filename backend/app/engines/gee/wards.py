import json
import os

from shapely.geometry import shape, Point
from shapely.ops import transform


# =========================================================
# CONFIGURATION
# =========================================================

WARD_DATA_PATH = os.path.join(
    os.path.dirname(__file__),
    "../../../data/wards/wards_bengaluru_gba.geojson"
)


# =========================================================
# LOAD WARD DATA
# =========================================================

def load_wards():
    """
    Load Bengaluru ward boundaries from GeoJSON.
    """

    if not os.path.exists(
        WARD_DATA_PATH
    ):
        raise FileNotFoundError(
            f"Ward GeoJSON not found: "
            f"{WARD_DATA_PATH}"
        )

    with open(
        WARD_DATA_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(
            file
        )

    features = data.get(
        "features",
        []
    )

    if not features:

        raise ValueError(
            "No ward features found "
            "in the GeoJSON file."
        )

    return features


# =========================================================
# NORMALIZE GEOJSON COORDINATES
# =========================================================

def normalize_geometry(
    geometry
):
    """
    Normalize ward geometry coordinates.

    The current ward GeoJSON stores coordinates
    in latitude/longitude order.

    Shapely expects:

        x = longitude
        y = latitude

    Therefore the coordinate axes are swapped.
    """

    return transform(
        lambda x, y, z=None: (
            y,
            x
        ),
        geometry
    )


# =========================================================
# GET WARD COUNT
# =========================================================

def get_ward_count():
    """
    Return the number of wards available
    in the loaded dataset.
    """

    wards = load_wards()

    return len(
        wards
    )


# =========================================================
# FIND WARD FOR LOCATION
# =========================================================

def get_ward_for_location(
    latitude,
    longitude
):
    """
    Find the ward containing the requested
    latitude/longitude point.

    Returns the original GeoJSON feature.
    """

    latitude = float(
        latitude
    )

    longitude = float(
        longitude
    )

    # -----------------------------------------------------
    # Coordinate validation
    # -----------------------------------------------------

    if not -90 <= latitude <= 90:

        raise ValueError(
            "Latitude must be between -90 and 90."
        )

    if not -180 <= longitude <= 180:

        raise ValueError(
            "Longitude must be between -180 and 180."
        )

    # -----------------------------------------------------
    # Create Shapely point
    #
    # Shapely:
    # x = longitude
    # y = latitude
    # -----------------------------------------------------

    point = Point(
        longitude,
        latitude
    )

    wards = load_wards()

    # =====================================================
    # SEARCH WARDS
    # =====================================================

    for feature in wards:

        geometry_data = feature.get(
            "geometry"
        )

        if not geometry_data:
            continue

        try:

            geometry = shape(
                geometry_data
            )

            geometry = normalize_geometry(
                geometry
            )

        except Exception:

            # Ignore invalid ward geometry
            # and continue searching.
            continue

        # -------------------------------------------------
        # covers() includes boundary points.
        # -------------------------------------------------

        if geometry.covers(
            point
        ):

            return feature

    # -----------------------------------------------------
    # No ward found
    # -----------------------------------------------------

    return None


# =========================================================
# GET ALL WARDS
# =========================================================

def get_all_wards():
    """
    Return all ward features.
    """

    return load_wards()