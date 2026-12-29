from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.engines.intelligence.heat_risk import (
    calculate_heat_risk
)


router = APIRouter(
    prefix="/simulate",
    tags=["simulation"]
)


# =========================================================
# REQUEST MODEL
# =========================================================

class SimulationRequest(BaseModel):

    # Current environmental values
    surface_temperature: float
    air_temperature: float
    heat_index: float
    ndvi: float = Field(
        ge=0.0,
        le=1.0
    )
    wind_speed: float = Field(
        ge=0.0
    )
    total_precipitation: float = Field(
        ge=0.0
    )
    land_cover: str

    # -----------------------------------------------------
    # MITIGATION SCENARIOS
    # -----------------------------------------------------

    ndvi_change: float = Field(
        default=0.0,
        ge=0.0,
        le=0.5
    )

    surface_temperature_change: float = Field(
        default=0.0,
        ge=0.0,
        le=10.0
    )

    wind_speed_change: float = Field(
        default=0.0,
        ge=0.0,
        le=5.0
    )


# =========================================================
# SIMULATION ENDPOINT
# =========================================================

@router.post("")
def simulate_heat_risk(
    request: SimulationRequest
):

    # =====================================================
    # CURRENT RISK
    # =====================================================

    current_features = {

        "surface_temperature":
            request.surface_temperature,

        "air_temperature":
            request.air_temperature,

        "heat_index":
            request.heat_index,

        "ndvi":
            request.ndvi,

        "wind_speed":
            request.wind_speed,

        "total_precipitation":
            request.total_precipitation,

        "land_cover":
            request.land_cover,
    }

    current_risk = calculate_heat_risk(
        current_features
    )


    # =====================================================
    # SCENARIO VALUES
    # =====================================================

    scenario_ndvi = min(
        request.ndvi +
        request.ndvi_change,
        1.0
    )

    scenario_surface_temperature = (
        request.surface_temperature -
        request.surface_temperature_change
    )

    scenario_wind_speed = (
        request.wind_speed +
        request.wind_speed_change
    )


    # =====================================================
    # SCENARIO FEATURES
    # =====================================================

    scenario_features = {

        "surface_temperature":
            scenario_surface_temperature,

        "air_temperature":
            request.air_temperature,

        "heat_index":
            request.heat_index,

        "ndvi":
            scenario_ndvi,

        "wind_speed":
            scenario_wind_speed,

        "total_precipitation":
            request.total_precipitation,

        "land_cover":
            request.land_cover,
    }


    # =====================================================
    # SCENARIO RISK
    # =====================================================

    scenario_risk = calculate_heat_risk(
        scenario_features
    )


    # =====================================================
    # CHANGE
    # =====================================================

    current_score = float(
        current_risk["heat_risk_score"]
    )

    scenario_score = float(
        scenario_risk["heat_risk_score"]
    )

    risk_change = (
        scenario_score -
        current_score
    )

    if current_score != 0:

        percentage_change = (
            risk_change /
            current_score
        ) * 100

    else:

        percentage_change = 0.0


    # =====================================================
    # RETURN
    # =====================================================

    return {

        "current": {

            "heat_risk_score":
                round(
                    current_score,
                    2
                ),

            "heat_risk_level":
                current_risk[
                    "heat_risk_level"
                ],

        },

        "scenario": {

            "heat_risk_score":
                round(
                    scenario_score,
                    2
                ),

            "heat_risk_level":
                scenario_risk[
                    "heat_risk_level"
                ],

            "ndvi":
                round(
                    scenario_ndvi,
                    3
                ),

            "surface_temperature":
                round(
                    scenario_surface_temperature,
                    2
                ),

            "wind_speed":
                round(
                    scenario_wind_speed,
                    2
                ),
        },

        "change": {

            "absolute":
                round(
                    risk_change,
                    2
                ),

            "percentage":
                round(
                    percentage_change,
                    2
                ),

            "direction":
                (
                    "reduced"
                    if risk_change < 0
                    else
                    "increased"
                    if risk_change > 0
                    else
                    "unchanged"
                )
        },

        "simulation_type":
            "scenario_adjusted_heat_risk",

        "note":
            (
                "Scenario result produced by "
                "recomputing the existing heat-risk "
                "engine with adjusted environmental "
                "inputs. It is an exploratory scenario, "
                "not a guaranteed real-world intervention "
                "outcome."
            )
    }