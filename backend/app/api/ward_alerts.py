# =========================================================
# WARD RISK RANKING + ALERT API
# =========================================================

from fastapi import APIRouter, HTTPException

from app.engines.intelligence.ward_alerts import (
    generate_ward_alerts
)


router = APIRouter()


@router.get("/ward-alerts")
def get_ward_alerts(top_n: int | None = None):

    # -----------------------------------------------------
    # VALIDATE top_n
    # -----------------------------------------------------

    if top_n is not None:

        if top_n <= 0:
            raise HTTPException(
                status_code=400,
                detail="top_n must be greater than 0."
            )

    # -----------------------------------------------------
    # GENERATE WARD ALERTS
    # -----------------------------------------------------

    try:

        result = generate_ward_alerts(top_n)

    except FileNotFoundError as error:

        print("Ward alert data error:", repr(error))

        raise HTTPException(
            status_code=404,
            detail="Ward risk data is not available."
        )

    except Exception as error:

        print("Ward alert error:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to calculate ward alerts."
        )

    return result