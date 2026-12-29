# =========================================================
# HEATSHIELD AI - RISK ESCALATION ENGINE
# =========================================================


def calculate_risk_escalation(risk_forecast):
    """
    Analyze a multi-day heat-risk forecast and determine
    whether heat risk is rising, falling, stable, or peaking.

    Parameters
    ----------
    risk_forecast : list
        List of forecast dictionaries containing:
        - date
        - future_heat_risk_score
        - future_heat_risk_level

    Returns
    -------
    dict
        Risk escalation intelligence.

    IMPORTANT:
        This is a prototype trend-analysis engine.
        It does not represent a clinical prediction.
    """

    # =====================================================
    # VALIDATE INPUT
    # =====================================================

    if not risk_forecast:
        return {
            "risk_trend": "UNKNOWN",
            "risk_change": 0,
            "risk_change_percent": 0,
            "peak_risk": None,
            "peak_day": None,
            "average_risk": None,
            "escalation_level": "UNKNOWN",
            "forecast_points": 0
        }

    # =====================================================
    # EXTRACT VALID RISK VALUES
    # =====================================================

    valid_forecast = []

    for day in risk_forecast:

        try:

            score = float(
                day.get(
                    "future_heat_risk_score",
                    0
                )
            )

            score = max(
                0.0,
                min(
                    100.0,
                    score
                )
            )

            valid_forecast.append({
                "date": day.get("date"),
                "score": score
            })

        except (
            TypeError,
            ValueError
        ):

            continue

    # =====================================================
    # HANDLE INVALID FORECAST
    # =====================================================

    if not valid_forecast:

        return {
            "risk_trend": "UNKNOWN",
            "risk_change": 0,
            "risk_change_percent": 0,
            "peak_risk": None,
            "peak_day": None,
            "average_risk": None,
            "escalation_level": "UNKNOWN",
            "forecast_points": 0
        }

    # =====================================================
    # RISK VALUES
    # =====================================================

    scores = [
        item["score"]
        for item in valid_forecast
    ]

    # =====================================================
    # STARTING RISK
    # =====================================================

    starting_risk = scores[0]

    # =====================================================
    # FINAL RISK
    # =====================================================

    final_risk = scores[-1]

    # =====================================================
    # TOTAL CHANGE
    # =====================================================

    risk_change = final_risk - starting_risk

    risk_change = round(
        risk_change,
        2
    )

    # =====================================================
    # CHANGE PERCENTAGE
    # =====================================================

    if starting_risk > 0:

        risk_change_percent = (
            risk_change
            / starting_risk
        ) * 100

    else:

        risk_change_percent = 0

    risk_change_percent = round(
        risk_change_percent,
        2
    )

    # =====================================================
    # PEAK RISK
    # =====================================================

    peak_item = max(
        valid_forecast,
        key=lambda item: item["score"]
    )

    peak_risk = round(
        peak_item["score"],
        2
    )

    peak_day = peak_item["date"]

    # =====================================================
    # AVERAGE RISK
    # =====================================================

    average_risk = (
        sum(scores)
        / len(scores)
    )

    average_risk = round(
        average_risk,
        2
    )

    # =====================================================
    # DAILY CHANGES
    # =====================================================

    daily_changes = []

    for index in range(
        1,
        len(scores)
    ):

        change = (
            scores[index]
            - scores[index - 1]
        )

        daily_changes.append(
            round(change, 2)
        )

    # =====================================================
    # TREND DETECTION
    # =====================================================

    if len(scores) == 1:

        risk_trend = "STABLE"

    else:

        positive_changes = sum(
            1
            for change in daily_changes
            if change > 2
        )

        negative_changes = sum(
            1
            for change in daily_changes
            if change < -2
        )

        if positive_changes >= 2:

            risk_trend = "RISING"

        elif negative_changes >= 2:

            risk_trend = "FALLING"

        elif (
            peak_item["score"] > starting_risk + 5
            and peak_item["score"] > final_risk + 5
        ):

            risk_trend = "PEAKING"

        else:

            risk_trend = "STABLE"

    # =====================================================
    # ESCALATION LEVEL
    # =====================================================

    absolute_change = abs(
        risk_change
    )

    if (
        risk_trend == "RISING"
        and absolute_change >= 25
    ):

        escalation_level = "CRITICAL"

    elif (
        risk_trend == "RISING"
        and absolute_change >= 15
    ):

        escalation_level = "HIGH"

    elif (
        risk_trend == "RISING"
        and absolute_change >= 7
    ):

        escalation_level = "MODERATE"

    elif risk_trend == "RISING":

        escalation_level = "LOW"

    else:

        escalation_level = "NONE"

    # =====================================================
    # RETURN
    # =====================================================

    return {

        "risk_trend":
            risk_trend,

        "risk_change":
            risk_change,

        "risk_change_percent":
            risk_change_percent,

        "peak_risk":
            peak_risk,

        "peak_day":
            peak_day,

        "average_risk":
            average_risk,

        "escalation_level":
            escalation_level,

        "forecast_points":
            len(valid_forecast),

        "daily_changes":
            daily_changes
    }