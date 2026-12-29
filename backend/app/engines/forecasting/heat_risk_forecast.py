# =========================================================
# HEATSHIELD AI - FUTURE HEAT RISK
# =========================================================


def calculate_future_heat_risk(
    heat_index,
    wbgt,
    utci,
    thermal_stress_score
):
    """
    Calculate a normalized future heat-risk score.

    Score:
        0 - 100

    This is a prototype relative heat-risk index.
    It is not a probability of illness or death.
    """

    heat_index = float(
        heat_index
    )

    wbgt = float(
        wbgt
    )

    utci = float(
        utci
    )

    thermal_stress = max(
        0.0,
        min(
            100.0,
            float(
                thermal_stress_score
            )
        )
    )

    # -----------------------------------------------------
    # HEAT INDEX SCORE
    # -----------------------------------------------------

    if heat_index < 27:
        heat_index_score = 10

    elif heat_index < 32:
        heat_index_score = 30

    elif heat_index < 41:
        heat_index_score = 60

    elif heat_index < 54:
        heat_index_score = 80

    else:
        heat_index_score = 100

    # -----------------------------------------------------
    # WBGT SCORE
    # -----------------------------------------------------

    if wbgt < 18:
        wbgt_score = 10

    elif wbgt < 23:
        wbgt_score = 30

    elif wbgt < 28:
        wbgt_score = 60

    elif wbgt < 31:
        wbgt_score = 80

    else:
        wbgt_score = 100

    # -----------------------------------------------------
    # UTCI SCORE
    # -----------------------------------------------------

    if utci < 26:
        utci_score = 10

    elif utci < 32:
        utci_score = 30

    elif utci < 38:
        utci_score = 60

    elif utci < 46:
        utci_score = 80

    else:
        utci_score = 100

    # -----------------------------------------------------
    # FINAL HEAT RISK
    # -----------------------------------------------------

    heat_risk_score = (
        0.25 * heat_index_score
        + 0.30 * wbgt_score
        + 0.25 * utci_score
        + 0.20 * thermal_stress
    )

    heat_risk_score = max(
        0.0,
        min(
            100.0,
            heat_risk_score
        )
    )

    heat_risk_score = round(
        heat_risk_score,
        2
    )

    # -----------------------------------------------------
    # CLASSIFICATION
    # -----------------------------------------------------

    if heat_risk_score < 25:
        heat_risk_level = "Low"

    elif heat_risk_score < 50:
        heat_risk_level = "Moderate"

    elif heat_risk_score < 75:
        heat_risk_level = "High"

    else:
        heat_risk_level = "Very High"

    return {

        "heat_index_score":
            round(
                heat_index_score,
                2
            ),

        "wbgt_score":
            round(
                wbgt_score,
                2
            ),

        "utci_score":
            round(
                utci_score,
                2
            ),

        "thermal_stress_score":
            round(
                thermal_stress,
                2
            ),

        "future_heat_risk_score":
            heat_risk_score,

        "future_heat_risk_level":
            heat_risk_level
    }


# =========================================================
# DAILY FORECAST HEAT RISK
# =========================================================

def calculate_forecast_heat_risk(
    heat_forecast
):
    """
    Add future heat-risk calculations to
    the daily heat forecast results.
    """

    results = []

    for day in heat_forecast:

        risk = calculate_future_heat_risk(
            heat_index=
                day["heat_index"],

            wbgt=
                day["wbgt"],

            utci=
                day["utci"],

            thermal_stress_score=
                day[
                    "thermal_stress_score"
                ]
        )

        result = {
            **day,
            **risk
        }

        results.append(
            result
        )

    return results


# =========================================================
# HOURLY FORECAST HEAT RISK
# =========================================================

def calculate_hourly_heat_risk(
    heat_forecast
):
    """
    Add future heat-risk calculations to
    hourly heat forecast results.
    """

    results = []

    for hour in heat_forecast:

        risk = calculate_future_heat_risk(
            heat_index=
                hour["heat_index"],

            wbgt=
                hour["wbgt"],

            utci=
                hour["utci"],

            thermal_stress_score=
                hour[
                    "thermal_stress_score"
                ]
        )

        result = {
            **hour,
            **risk
        }

        results.append(
            result
        )

    return results