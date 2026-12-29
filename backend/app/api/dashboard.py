# =========================================================
# HEATSHIELD AI - CITY DASHBOARD / SUMMARY API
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

from app.engines.intelligence.heat_risk_trend import (
    calculate_heat_risk_trend
)

from app.engines.intelligence.alert_engine import (
    generate_heat_alert
)

from app.engines.intelligence.alert_escalation import (
    calculate_alert_escalation
)

from app.engines.intelligence.ward_alerts import (
    generate_ward_alerts
)

from app.engines.gee.wards import (
    get_ward_for_location
)

from app.engines.intelligence.ward_engine import (
    process_ward
)


router = APIRouter()


# =========================================================
# DASHBOARD API
# =========================================================

@router.get("/dashboard")
def get_dashboard(
    lat: float,
    lon: float,
    days: int = 5,
    top_n: int = 5
):
    """
    City Dashboard / Summary API.

    Returns a unified dashboard payload containing:

    - Current environmental conditions
    - Human health impact indicators
    - Heat-risk explanation
    - Forecast summary
    - Heatwave information
    - Risk escalation and trend
    - Unified heat alert
    - Selected ward information
    - Top ward alerts
    - Intervention priorities
    - Public-health recommendations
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
    # VALIDATE FORECAST DAYS
    # =====================================================

    if days not in [3, 5]:
        raise HTTPException(
            status_code=400,
            detail="Forecast days must be either 3 or 5."
        )

    # =====================================================
    # VALIDATE TOP WARDS
    # =====================================================

    if top_n <= 0:
        raise HTTPException(
            status_code=400,
            detail="top_n must be greater than 0."
        )

    try:

        # =================================================
        # EARTH ENGINE POINT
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
        # CURRENT RISK
        # =================================================

        current_risk = {
            "heat_risk_score":
                features["heat_risk_score"],

            "heat_risk_level":
                features["heat_risk_level"],

            "vulnerability_score":
                features["vulnerability_score"],

            "vulnerability_level":
                features["vulnerability_level"],

            "mortality_risk_score":
                features["mortality_risk_score"],

            "mortality_risk_level":
                features["mortality_risk_level"],

            "hospitalization_risk_score":
                features["hospitalization_risk_score"],

            "hospitalization_risk_level":
                features["hospitalization_risk_level"],

            "thermal_stress_score":
                features["thermal_stress_score"],

            "thermal_stress_level":
                features["thermal_stress_level"]
        }

        # =================================================
        # CURRENT CONDITIONS
        # =================================================

        current_conditions = {
            "air_temperature":
                features.get("air_temperature"),

            "relative_humidity":
                features.get("relative_humidity"),

            "dew_point":
                features.get("dew_point"),

            "wind_speed":
                features.get("wind_speed"),

            "solar_radiation":
                features.get("solar_radiation"),

            "surface_temperature":
                features.get("surface_temperature"),

            "heat_index":
                features.get("heat_index"),

            "wbgt":
                features.get("wbgt"),

            "utci":
                features.get("utci"),

            "mrt":
                features.get("mrt"),

            "thermal_stress_score":
                features.get("thermal_stress_score"),

            "thermal_stress_level":
                features.get("thermal_stress_level"),

            "uhi":
                features.get("uhi"),

            "heat_risk_score":
                features.get("heat_risk_score"),

            "heat_risk_level":
                features.get("heat_risk_level")
        }

        # =================================================
        # HUMAN HEALTH IMPACT
        # =================================================

        health_impact = {
            "vulnerability": {
                "score":
                    features.get("vulnerability_score"),

                "level":
                    features.get("vulnerability_level")
            },

            "elderly_exposure": {
                "score":
                    features.get("elderly_exposure_score"),

                "level":
                    features.get("elderly_exposure_level"),

                "elderly_percentage":
                    features.get("elderly_percentage")
            },

            "population_at_risk":
                features.get("population_at_risk"),

            "mortality_risk": {
                "score":
                    features.get("mortality_risk_score"),

                "level":
                    features.get("mortality_risk_level")
            },

            "hospitalization_risk": {
                "score":
                    features.get("hospitalization_risk_score"),

                "level":
                    features.get("hospitalization_risk_level")
            },

            "outdoor_worker_exposure": {
                "score":
                    features.get("outdoor_worker_exposure_score"),

                "level":
                    features.get("outdoor_worker_exposure_level")
            }
        }

        # =================================================
        # INTERVENTION PRIORITIES
        # =================================================

        intervention = {
            "intervention_priority": {
                "score":
                    features.get("intervention_priority_score"),

                "level":
                    features.get("intervention_priority_level")
            },

            "cooling_intervention": {
                "score":
                    features.get("cooling_priority_score"),

                "level":
                    features.get("cooling_priority_level"),

                "recommended_intervention":
                    features.get(
                        "recommended_intervention"
                    )
            },

            "tree_priority": {
                "score":
                    features.get("tree_priority_score"),

                "level":
                    features.get("tree_priority_level")
            }
        }

        # =================================================
        # FORECAST
        # =================================================

        weather_result = get_weather_forecast(
            lat,
            lon,
            forecast_days=days
        )

        heat_forecast = (
            calculate_forecast_heat_metrics_for_days(
                weather_result["forecast"]
            )
        )

        risk_forecast = calculate_forecast_heat_risk(
            heat_forecast
        )

        heatwave = detect_heatwave(
            risk_forecast
        )

        risk_escalation = calculate_risk_escalation(
            risk_forecast
        )

        heat_risk_trend = calculate_heat_risk_trend(
            risk_forecast
        )

        # =================================================
        # FORECAST SUMMARY
        # =================================================

        peak_risk = None

        if risk_forecast:
            peak_risk = max(
                risk_forecast,
                key=lambda item: float(
                    item.get(
                        "future_heat_risk_score",
                        0
                    )
                )
            )

        forecast_summary = {
            "forecast_days": days,

            "timezone":
                weather_result.get("timezone"),

            "risk_trend":
                heat_risk_trend,

            "risk_escalation":
                risk_escalation,

            "heatwave":
                heatwave,

            "peak_risk": peak_risk,

            "daily_forecast":
                risk_forecast
        }

        # =================================================
        # UNIFIED HEAT ALERT
        # =================================================

        alert = generate_heat_alert(

            heat_risk_score=
                features["heat_risk_score"],

            heat_risk_level=
                features["heat_risk_level"],

            vulnerability_score=
                features["vulnerability_score"],

            vulnerability_level=
                features["vulnerability_level"],

            mortality_risk_score=
                features["mortality_risk_score"],

            mortality_risk_level=
                features["mortality_risk_level"],

            hospitalization_risk_score=
                features["hospitalization_risk_score"],

            hospitalization_risk_level=
                features["hospitalization_risk_level"],

            thermal_stress_score=
                features["thermal_stress_score"],

            thermal_stress_level=
                features["thermal_stress_level"],

            heatwave_detected=
                heatwave.get(
                    "heatwave_detected",
                    False
                ),

            heatwave_severity=
                heatwave.get(
                    "severity",
                    "None"
                ),

            risk_trend=
                risk_escalation.get(
                    "risk_trend"
                ),

            escalation_level=
                risk_escalation.get(
                    "escalation_level"
                )
        )

        alert_escalation = calculate_alert_escalation(
            alert_level=alert.get("alert_level"),
            heat_risk_score=features.get("heat_risk_score"),
            vulnerability_score=features.get("vulnerability_score"),
            mortality_risk_score=features.get("mortality_risk_score"),
            hospitalization_risk_score=features.get(
                "hospitalization_risk_score"
            ),
            thermal_stress_score=features.get("thermal_stress_score"),
            population_at_risk_percent=features.get(
                "population_at_risk_percent"
            ),
            action_priority_score=features.get("action_priority_score"),
            risk_trend=risk_escalation.get("risk_trend"),
            risk_change=risk_escalation.get("risk_change"),
            escalation_level=risk_escalation.get("escalation_level"),
            heatwave_detected=heatwave.get(
                "heatwave_detected",
                False
            ),
            heatwave_severity=heatwave.get(
                "severity",
                "None"
            ),
        )

        # =================================================
        # SELECTED WARD
        # =================================================

        ward = None

        try:

            ward_result = get_ward_for_location(
                lat,
                lon
            )

            if ward_result is not None:
                ward = process_ward(
                    ward_result
                )

        except Exception as error:

            print(
                "Dashboard ward lookup warning:",
                repr(error)
            )

        # =================================================
        # TOP WARD ALERTS
        # =================================================

        top_wards = None

        try:

            top_wards = generate_ward_alerts(
                top_n
            )

        except Exception as error:

            print(
                "Dashboard ward alerts warning:",
                repr(error)
            )

        # =================================================
        # RECOMMENDATIONS
        # =================================================

        recommendations = features.get(
            "recommendations",
            []
        )

        public_health_recommendations = features.get(
            "public_health_recommendations",
            {}
        )

        # =================================================
        # RESPONSE
        # =================================================

        return {

            "location": {
                "latitude": lat,
                "longitude": lon
            },

            "current_conditions":
                current_conditions,

            "current_risk":
                current_risk,

            "health_impact":
                health_impact,

            "intervention":
                intervention,

            "population": {
                "population":
                    features.get("population"),

                "population_density":
                    features.get("population_density"),

                "population_year":
                    features.get("population_year")
            },

            "explainable_heat_risk":
                features.get(
                    "explainable_heat_risk"
                ),


            "action_plan":
                features.get(
                    "action_plan"
                ),

            "historical_heat_anomaly":
                features.get(
                    "historical_heat_anomaly"
                ),

            "forecast":
                forecast_summary,

            "alert":
                alert,

            "alert_escalation":
                alert_escalation,

            "ward":
                ward,

            "top_ward_alerts":
                top_wards,

            "recommendations":
                recommendations,

            "public_health_recommendations":
                public_health_recommendations
        }

    except HTTPException:
        raise

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        print(
            "Dashboard API error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to generate dashboard summary."
        )
