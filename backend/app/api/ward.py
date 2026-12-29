from fastapi import APIRouter, HTTPException

import json
import os

from app.engines.intelligence.ward_engine import (
    process_ward
)

from app.engines.gee.wards import (
    get_ward_for_location
)


router = APIRouter()


# =========================================================
# WARD API
# =========================================================

@router.get("/ward")
def get_ward(
    lat: float,
    lon: float
):
    """
    Return HeatShieldAI risk information
    for the ward containing the requested
    latitude/longitude.
    """

    # =====================================================
    # VALIDATE COORDINATES
    # =====================================================

    if not -90 <= lat <= 90:

        raise HTTPException(
            status_code=400,
            detail="Latitude must be between -90 and 90."
        )

    if not -180 <= lon <= 180:

        raise HTTPException(
            status_code=400,
            detail="Longitude must be between -180 and 180."
        )

    # =====================================================
    # FIND WARD
    # =====================================================

    try:

        ward_result = get_ward_for_location(
            lat,
            lon
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        print(
            "Ward lookup error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to find ward."
        )

    # =====================================================
    # WARD NOT FOUND
    # =====================================================

    if ward_result is None:

        raise HTTPException(
            status_code=404,
            detail="No ward found for the requested location."
        )

    # =====================================================
    # PROCESS WARD
    # =====================================================

    try:

        result = process_ward(
            ward_result
        )

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        print(
            "Ward processing error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to calculate ward risk."
        )

    # =====================================================
    # RESPONSE
    # =====================================================

    return {

        "location": {

            "latitude":
                lat,

            "longitude":
                lon
        },

        "ward":
            result
    }

