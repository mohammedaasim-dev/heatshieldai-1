# =========================================================
# HEATSHIELD AI - HEAT ALERT API
# =========================================================

import ee

from fastapi import APIRouter, HTTPException

from app.engines.feature_engineering import (
    extract_features
)

from app.engines.forecasting.weather_forecast import (
    get_weather_forecast
)

from app.engines.forecasting.heat_forecast import (
    calculate_forecast_heat_metrics_for_days
)

from app.engines.forecasting.heat_risk_forecast import (
    calculate_forecast_heat_risk
)

from app.engines.forecasting.heatwave import (
    detect_heatwave
)

from app.engines.forecasting.risk_escalation import (
    calculate_risk_escalation
)

from app.engines.intelligence.alert_engine import (
    generate_heat_alert
)

from app.engines.intelligence.alert_escalation import (
    calculate_alert_escalation
)


router = APIRouter()


# =========================================================
# ALERT ENDPOINT
# =========================================================

@router.get("/alert")
def get_heat_alert(
    lat: float,
    lon: float,
    days: int = 5
):
    """
    Generate a unified heat-health alert
    using current conditions and forecast risk.
    """

    try:

        # =================================================
        # CREATE EARTH ENGINE POINT
        # =================================================

        point = ee.Geometry.Point(
            [lon, lat]
        )

        # =================================================
        # CURRENT ENVIRONMENT
        # =================================================

        features = extract_features(
            point
        )

        # =================================================
        # CURRENT RISK DATA
        #
        # extract_features() returns these values
        # directly at the top level.
        # =================================================

        heat_risk = {
            "heat_risk_score":
                features["heat_risk_score"],

            "heat_risk_level":
                features["heat_risk_level"]
        }

        vulnerability = {
            "vulnerability_score":
                features["vulnerability_score"],

            "vulnerability_level":
                features["vulnerability_level"]
        }

        mortality_risk = {
            "mortality_risk_score":
                features["mortality_risk_score"],

            "mortality_risk_level":
                features["mortality_risk_level"]
        }

        hospitalization_risk = {
            "hospitalization_risk_score":
                features[
                    "hospitalization_risk_score"
                ],

            "hospitalization_risk_level":
                features[
                    "hospitalization_risk_level"
                ]
        }

        thermal_stress = {
            "thermal_stress_score":
                features[
                    "thermal_stress_score"
                ],

            "thermal_stress_level":
                features[
                    "thermal_stress_level"
                ],

            "wbgt":
                features[
                    "wbgt"
                ]
        }

        # =================================================
        # WEATHER FORECAST
        # =================================================

        weather_forecast = get_weather_forecast(
            lat,
            lon,
            days
        )

        # =================================================
        # HEAT FORECAST
        # =================================================

        heat_forecast = (
            calculate_forecast_heat_metrics_for_days(
                weather_forecast["forecast"]
            )
        )

        risk_forecast = calculate_forecast_heat_risk(
            heat_forecast
        )

        # =================================================
        # HEATWAVE DETECTION
        # =================================================

        heatwave = detect_heatwave(
            risk_forecast
        )

        # =================================================
        # RISK ESCALATION
        # =================================================

        risk_escalation = (
            calculate_risk_escalation(
                risk_forecast
            )
        )

        # =================================================
        # HEATWAVE INFORMATION
        # =================================================

        heatwave_detected = heatwave.get(
            "heatwave_detected",
            False
        )

        heatwave_severity = heatwave.get(
            "severity",
            "None"
        )

        # =================================================
        # GENERATE ALERT
        # =================================================

        alert = generate_heat_alert(

            heat_risk_score=heat_risk[
                "heat_risk_score"
            ],

            heat_risk_level=heat_risk[
                "heat_risk_level"
            ],

            vulnerability_score=vulnerability[
                "vulnerability_score"
            ],

            vulnerability_level=vulnerability[
                "vulnerability_level"
            ],

            mortality_risk_score=mortality_risk[
                "mortality_risk_score"
            ],

            mortality_risk_level=mortality_risk[
                "mortality_risk_level"
            ],

            hospitalization_risk_score=(
                hospitalization_risk[
                    "hospitalization_risk_score"
                ]
            ),

            hospitalization_risk_level=(
                hospitalization_risk[
                    "hospitalization_risk_level"
                ]
            ),

            thermal_stress_score=thermal_stress[
                "thermal_stress_score"
            ],

            thermal_stress_level=thermal_stress[
                "thermal_stress_level"
            ],

            heatwave_detected=heatwave_detected,

            heatwave_severity=heatwave_severity,

            risk_trend=risk_escalation[
                "risk_trend"
            ],

            escalation_level=risk_escalation[
                "escalation_level"
            ]
        )

        # =================================================
        # ALERT ESCALATION INTELLIGENCE
        # =================================================

        alert_escalation = calculate_alert_escalation(
            alert_level=alert.get("alert_level"),
            heat_risk_score=features.get("heat_risk_score"),
            vulnerability_score=features.get("vulnerability_score"),
            mortality_risk_score=features.get("mortality_risk_score"),
            hospitalization_risk_score=features.get("hospitalization_risk_score"),
            thermal_stress_score=features.get("thermal_stress_score"),
            population_at_risk_percent=features.get("population_at_risk_percent"),
            action_priority_score=features.get("action_priority_score"),
            risk_trend=risk_escalation.get("risk_trend"),
            risk_change=risk_escalation.get("risk_change"),
            escalation_level=risk_escalation.get("escalation_level"),
            heatwave_detected=heatwave_detected,
            heatwave_severity=heatwave_severity,
        )

        # =================================================
        # RETURN RESPONSE
        # =================================================

        return {

            "location": {

                "latitude":
                    lat,

                "longitude":
                    lon
            },

            "alert":
                alert,

            "alert_escalation":
                alert_escalation,

            "current_risk": {

                "heat_risk":
                    heat_risk,

                "vulnerability":
                    vulnerability,

                "mortality_risk":
                    mortality_risk,

                "hospitalization_risk":
                    hospitalization_risk,

                "thermal_stress":
                    thermal_stress
            },

            "risk_escalation":
                risk_escalation,

            "heatwave":
                heatwave
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )