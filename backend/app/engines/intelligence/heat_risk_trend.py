# =========================================================
# HEAT RISK TREND / TIME-SERIES ANALYTICS
# =========================================================


def calculate_heat_risk_trend(risk_forecast):
    """
    Analyze heat-risk values across a forecast period.

    Returns:
        - starting risk
        - ending risk
        - absolute change
        - percentage change
        - peak risk
        - peak day
        - average risk
        - trend
        - daily changes
    """

    if not risk_forecast:
        return {
            "trend": "Stable",
            "starting_risk": 0.0,
            "ending_risk": 0.0,
            "risk_change": 0.0,
            "risk_change_percent": 0.0,
            "peak_risk": 0.0,
            "peak_day": None,
            "average_risk": 0.0,
            "daily_changes": []
        }

    risk_values = []

    for day in risk_forecast:
        risk = float(
            day.get("future_heat_risk_score", 0)
        )

        risk_values.append({
            "date": day.get("date"),
            "risk": risk
        })

    if not risk_values:
        return {
            "trend": "Stable",
            "starting_risk": 0.0,
            "ending_risk": 0.0,
            "risk_change": 0.0,
            "risk_change_percent": 0.0,
            "peak_risk": 0.0,
            "peak_day": None,
            "average_risk": 0.0,
            "daily_changes": []
        }

    # =====================================================
    # STARTING / ENDING RISK
    # =====================================================

    starting_risk = risk_values[0]["risk"]
    ending_risk = risk_values[-1]["risk"]

    risk_change = ending_risk - starting_risk

    if starting_risk != 0:
        risk_change_percent = (
            risk_change / abs(starting_risk)
        ) * 100
    else:
        risk_change_percent = 0.0


    # =====================================================
    # PEAK RISK
    # =====================================================

    peak_entry = max(
        risk_values,
        key=lambda item: item["risk"]
    )

    peak_risk = peak_entry["risk"]
    peak_day = peak_entry["date"]


    # =====================================================
    # AVERAGE RISK
    # =====================================================

    average_risk = (
        sum(item["risk"] for item in risk_values)
        / len(risk_values)
    )


    # =====================================================
    # DAILY CHANGES
    # =====================================================

    daily_changes = []

    for index in range(1, len(risk_values)):

        change = (
            risk_values[index]["risk"]
            - risk_values[index - 1]["risk"]
        )

        daily_changes.append(round(change, 2))


    # =====================================================
    # TREND
    # =====================================================

    if not daily_changes:

        trend = "Stable"

    else:

        average_daily_change = (
            sum(daily_changes)
            / len(daily_changes)
        )

        if average_daily_change > 2:
            trend = "Rising"

        elif average_daily_change < -2:
            trend = "Falling"

        else:
            trend = "Stable"


    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {
        "trend": trend,
        "starting_risk": round(starting_risk, 2),
        "ending_risk": round(ending_risk, 2),
        "risk_change": round(risk_change, 2),
        "risk_change_percent": round(
            risk_change_percent,
            2
        ),
        "peak_risk": round(peak_risk, 2),
        "peak_day": peak_day,
        "average_risk": round(average_risk, 2),
        "daily_changes": daily_changes
    }