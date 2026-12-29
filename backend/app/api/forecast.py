from fastapi import APIRouter, HTTPException

from app.engines.forecasting.weather_forecast import (
    get_weather_forecast
)

from app.engines.forecasting.heat_forecast import (
    calculate_forecast_heat_metrics_for_days,
    calculate_hourly_heat_metrics_for_hours
)

from app.engines.forecasting.heat_risk_forecast import (
    calculate_forecast_heat_risk,
    calculate_hourly_heat_risk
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




router = APIRouter()


# =========================================================
# HOURLY PEAK RISK
# =========================================================

def calculate_hourly_peak(
    hourly_forecast
):
    """
    Find the hour with the highest
    future heat-risk score.
    """

    if not hourly_forecast:

        return None

    peak_hour = max(
        hourly_forecast,
        key=lambda hour:
            float(
                hour.get(
                    "future_heat_risk_score",
                    0
                )
            )
    )

    return {

        "time":
            peak_hour.get(
                "time"
            ),

        "future_heat_risk_score":
            peak_hour.get(
                "future_heat_risk_score"
            ),

        "future_heat_risk_level":
            peak_hour.get(
                "future_heat_risk_level"
            ),

        "air_temperature":
            peak_hour.get(
                "air_temperature"
            ),

        "heat_index":
            peak_hour.get(
                "heat_index"
            ),

        "wbgt":
            peak_hour.get(
                "wbgt"
            ),

        "utci":
            peak_hour.get(
                "utci"
            ),

        "thermal_stress_score":
            peak_hour.get(
                "thermal_stress_score"
            ),

        "thermal_stress_level":
            peak_hour.get(
                "thermal_stress_level"
            )
    }


# =========================================================
# FORECAST API
# =========================================================

@router.get("/forecast")
def get_forecast(
    lat: float,
    lon: float,
    days: int = 5
):
    """
    HeatShieldAI forecast API.

    Returns:
    - Daily weather forecast
    - Hourly weather forecast
    - Heat Index
    - WBGT
    - MRT
    - UTCI
    - Thermal Stress
    - Future Heat Risk
    - Hourly Peak Risk
    - Heatwave detection
    - Risk escalation
    """

    # =====================================================
    # VALIDATE COORDINATES
    # =====================================================

    if not -90 <= lat <= 90:

        raise HTTPException(
            status_code=400,
            detail=(
                "Latitude must be between "
                "-90 and 90."
            )
        )

    if not -180 <= lon <= 180:

        raise HTTPException(
            status_code=400,
            detail=(
                "Longitude must be between "
                "-180 and 180."
            )
        )

    # =====================================================
    # VALIDATE FORECAST DAYS
    # =====================================================

    if days not in [3, 5]:

        raise HTTPException(
            status_code=400,
            detail=(
                "Forecast days must be "
                "either 3 or 5."
            )
        )

    try:

        # =================================================
        # WEATHER FORECAST
        # =================================================

        weather_result = get_weather_forecast(
            lat,
            lon,
            forecast_days=days
        )

        # =================================================
        # DAILY HEAT METRICS
        # =================================================

        heat_forecast = (
            calculate_forecast_heat_metrics_for_days(
                weather_result[
                    "forecast"
                ]
            )
        )

        # =================================================
        # DAILY FUTURE HEAT RISK
        # =================================================

        risk_forecast = (
            calculate_forecast_heat_risk(
                heat_forecast
            )
        )

        # =================================================
        # HOURLY HEAT METRICS
        # =================================================

        hourly_heat_forecast = (
            calculate_hourly_heat_metrics_for_hours(
                weather_result[
                    "hourly_forecast"
                ]
            )
        )

        # =================================================
        # HOURLY FUTURE HEAT RISK
        # =================================================

        hourly_risk_forecast = (
            calculate_hourly_heat_risk(
                hourly_heat_forecast
            )
        )

        # =================================================
        # HOURLY PEAK
        # =================================================

        hourly_peak = calculate_hourly_peak(
            hourly_risk_forecast
        )

        # =================================================
        # HEATWAVE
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

        # =====================================================
        # HEAT RISK TREND
        # =====================================================

        heat_risk_trend = calculate_heat_risk_trend(
            risk_forecast
        )

        # =================================================
        # RESPONSE
        # =================================================

        return {

            "location": {

                "latitude":
                    lat,

                "longitude":
                    lon
            },

            "forecast_days":
                days,

            "timezone":
                weather_result.get(
                    "timezone"
                ),

            # ---------------------------------------------
            # DAILY
            # ---------------------------------------------

            "forecast":
                risk_forecast,

            # ---------------------------------------------
            # HOURLY
            # ---------------------------------------------

            "hourly_forecast":
                hourly_risk_forecast,

            "hourly_peak":
                hourly_peak,

            # ---------------------------------------------
            # EXISTING INTELLIGENCE
            # ---------------------------------------------

            "heatwave":
                heatwave,

            "risk_escalation":
                risk_escalation,

            "heat_risk_trend":
                heat_risk_trend
        }

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        print(
            "Forecast API error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Unable to calculate "
                "heat forecast."
            )
        )