from typing import Optional

from fastapi import APIRouter, HTTPException
import ee

from app.engines.feature_engineering import extract_features


router = APIRouter()


@router.get("/health")
def health_check():
    """
    Basic API health check.
    """

    return {
        "status": "ok",
        "service": "HeatShieldAI backend"
    }


@router.get("/environment")
def get_environment(
    lat: float,
    lon: float,
    date: Optional[str] = None
):
    """
    HeatShieldAI Environment API.

    date=None:
        Live weather + cached satellite data.

    date provided:
        Historical ERA5 weather + cached satellite data.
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
    # CREATE EARTH ENGINE POINT
    # =====================================================

    point = ee.Geometry.Point(
        [lon, lat]
    )

    # =====================================================
    # FEATURE ENGINEERING
    # =====================================================

    try:

        features = extract_features(
            point,
            date
        )

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        print(
            "Environment API error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to calculate environmental features."
        )

    # =====================================================
    # RESPONSE
    # =====================================================

    response = {
        "location": {
            "latitude": lat,
            "longitude": lon
        },

        "mode": features[
            "mode"
        ],

        "features": features
    }

    # Historical requests include requested date
    if date is not None:

        response["date"] = date

    return response