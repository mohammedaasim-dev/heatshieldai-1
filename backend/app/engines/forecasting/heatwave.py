# =========================================================
# HEATSHIELD AI - HEATWAVE DETECTION
# =========================================================


def detect_heatwave(
    heat_forecast,
    risk_threshold=50.0,
    min_consecutive_days=3
):
    """
    Detect and analyze a potential heatwave from
    forecast data.

    A heatwave is detected when the forecast contains
    at least `min_consecutive_days` consecutive days
    with future heat-risk scores at or above
    `risk_threshold`.

    Additional intelligence:
        - Duration
        - Average risk
        - Peak risk
        - Peak day
        - Heatwave intensity
        - Severity

    IMPORTANT
    ---------
    This is a prototype forecast-based detection rule.

    It is NOT an official meteorological heatwave
    declaration.
    """

    # -----------------------------------------------------
    # NO FORECAST DATA
    # -----------------------------------------------------

    if not heat_forecast:

        return {
            "heatwave_detected": False,
            "heatwave_days": 0,
            "heatwave_start": None,
            "heatwave_end": None,
            "heatwave_duration": 0,
            "heatwave_average_risk": 0.0,
            "heatwave_peak_risk": 0.0,
            "heatwave_peak_day": None,
            "heatwave_intensity": 0.0,
            "heatwave_severity": "None"
        }

    # -----------------------------------------------------
    # TRACK CONSECUTIVE HIGH-RISK DAYS
    # -----------------------------------------------------

    current_streak = []
    heatwave_streaks = []

    for day in heat_forecast:

        risk_score = float(
            day.get(
                "future_heat_risk_score",
                0
            )
        )

        if risk_score >= risk_threshold:

            current_streak.append(day)

        else:

            if len(current_streak) >= min_consecutive_days:

                heatwave_streaks.append(
                    current_streak
                )

            current_streak = []

    # -----------------------------------------------------
    # CHECK FINAL STREAK
    # -----------------------------------------------------

    if len(current_streak) >= min_consecutive_days:

        heatwave_streaks.append(
            current_streak
        )

    # -----------------------------------------------------
    # NO HEATWAVE
    # -----------------------------------------------------

    if not heatwave_streaks:

        return {
            "heatwave_detected": False,
            "heatwave_days": 0,
            "heatwave_start": None,
            "heatwave_end": None,
            "heatwave_duration": 0,
            "heatwave_average_risk": 0.0,
            "heatwave_peak_risk": 0.0,
            "heatwave_peak_day": None,
            "heatwave_intensity": 0.0,
            "heatwave_severity": "None"
        }

    # -----------------------------------------------------
    # SELECT LONGEST STREAK
    # -----------------------------------------------------

    longest_streak = max(
        heatwave_streaks,
        key=len
    )

    # -----------------------------------------------------
    # DURATION
    # -----------------------------------------------------

    heatwave_days = len(
        longest_streak
    )

    heatwave_duration = heatwave_days

    heatwave_start = longest_streak[0].get(
        "date"
    )

    heatwave_end = longest_streak[-1].get(
        "date"
    )

    # -----------------------------------------------------
    # RISK VALUES
    # -----------------------------------------------------

    risk_values = [
        float(
            day.get(
                "future_heat_risk_score",
                0
            )
        )
        for day in longest_streak
    ]

    # -----------------------------------------------------
    # AVERAGE RISK
    # -----------------------------------------------------

    average_risk = (
        sum(risk_values)
        / heatwave_days
    )

    average_risk = round(
        average_risk,
        2
    )

    # -----------------------------------------------------
    # PEAK RISK
    # -----------------------------------------------------

    peak_risk = max(
        risk_values
    )

    peak_index = risk_values.index(
        peak_risk
    )

    peak_day = longest_streak[
        peak_index
    ].get(
        "date"
    )

    peak_risk = round(
        peak_risk,
        2
    )

    # -----------------------------------------------------
    # HEATWAVE INTENSITY
    # -----------------------------------------------------
    #
    # Intensity represents how far the peak risk
    # exceeds the detection threshold.
    #
    # Example:
    #
    # threshold = 50
    # peak risk = 78
    #
    # intensity = 28
    # -----------------------------------------------------

    heatwave_intensity = (
        peak_risk
        - risk_threshold
    )

    heatwave_intensity = max(
        0.0,
        heatwave_intensity
    )

    heatwave_intensity = round(
        heatwave_intensity,
        2
    )

    # -----------------------------------------------------
    # SEVERITY
    # -----------------------------------------------------

    if average_risk < 60:

        severity = "Moderate"

    elif average_risk < 75:

        severity = "High"

    else:

        severity = "Very High"

    # -----------------------------------------------------
    # RESULT
    # -----------------------------------------------------

    return {
        "heatwave_detected": True,

        "heatwave_days":
            heatwave_days,

        "heatwave_start":
            heatwave_start,

        "heatwave_end":
            heatwave_end,

        "heatwave_duration":
            heatwave_duration,

        "heatwave_average_risk":
            average_risk,

        "heatwave_peak_risk":
            peak_risk,

        "heatwave_peak_day":
            peak_day,

        "heatwave_intensity":
            heatwave_intensity,

        "heatwave_severity":
            severity
    }