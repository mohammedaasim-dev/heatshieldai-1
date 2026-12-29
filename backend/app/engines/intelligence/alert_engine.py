# =========================================================
# HEATSHIELD AI - AUTOMATED HEAT ALERT ENGINE
# =========================================================


def generate_heat_alert(
    heat_risk_score,
    heat_risk_level,
    vulnerability_score,
    vulnerability_level,
    mortality_risk_score,
    mortality_risk_level,
    hospitalization_risk_score,
    hospitalization_risk_level,
    thermal_stress_score,
    thermal_stress_level,
    heatwave_detected=False,
    heatwave_severity="None",
    risk_trend="STABLE",
    escalation_level="NONE"
):
    """
    Generate a unified heat-health alert.

    This engine combines:
        - Heat risk
        - Vulnerability
        - Mortality risk
        - Hospitalization risk
        - Thermal stress
        - Heatwave detection
        - Future risk escalation

    Alert levels:
        SAFE
        WATCH
        WARNING
        DANGER
        CRITICAL

    This is a decision-support alert system and not
    a medical diagnosis.
    """

    # =====================================================
    # NORMALIZE INPUTS
    # =====================================================

    heat_risk_score = float(
        heat_risk_score or 0
    )

    vulnerability_score = float(
        vulnerability_score or 0
    )

    mortality_risk_score = float(
        mortality_risk_score or 0
    )

    hospitalization_risk_score = float(
        hospitalization_risk_score or 0
    )

    thermal_stress_score = float(
        thermal_stress_score or 0
    )

    heat_risk_level = str(
        heat_risk_level or ""
    ).lower()

    vulnerability_level = str(
        vulnerability_level or ""
    ).lower()

    mortality_risk_level = str(
        mortality_risk_level or ""
    ).lower()

    hospitalization_risk_level = str(
        hospitalization_risk_level or ""
    ).lower()

    thermal_stress_level = str(
        thermal_stress_level or ""
    ).lower()

    heatwave_severity = str(
        heatwave_severity or "none"
    ).lower()

    risk_trend = str(
        risk_trend or "stable"
    ).upper()

    escalation_level = str(
        escalation_level or "none"
    ).upper()

    # =====================================================
    # CRITICAL CONDITIONS
    # =====================================================

    critical_conditions = []

    if heatwave_detected:

        critical_conditions.append(
            "Heatwave detected"
        )

    if escalation_level == "CRITICAL":

        critical_conditions.append(
            "Rapid heat-risk escalation"
        )

    if heat_risk_score >= 75:

        critical_conditions.append(
            "Very high heat risk"
        )

    if mortality_risk_score >= 75:

        critical_conditions.append(
            "Very high mortality risk"
        )

    if hospitalization_risk_score >= 75:

        critical_conditions.append(
            "Very high hospitalization risk"
        )

    if thermal_stress_score >= 75:

        critical_conditions.append(
            "Very high thermal stress"
        )

    # =====================================================
    # DANGER CONDITIONS
    # =====================================================

    danger_conditions = []

    if heat_risk_score >= 60:

        danger_conditions.append(
            "High heat-risk conditions"
        )

    if mortality_risk_score >= 60:

        danger_conditions.append(
            "High mortality risk"
        )

    if hospitalization_risk_score >= 60:

        danger_conditions.append(
            "High hospitalization risk"
        )

    if vulnerability_score >= 75:

        danger_conditions.append(
            "Very high population vulnerability"
        )

    if thermal_stress_score >= 60:

        danger_conditions.append(
            "High thermal stress"
        )

    if heatwave_severity in (
        "severe",
        "extreme"
    ):

        danger_conditions.append(
            "Severe heatwave conditions"
        )

    # =====================================================
    # WARNING CONDITIONS
    # =====================================================

    warning_conditions = []

    if heat_risk_score >= 40:

        warning_conditions.append(
            "Elevated heat risk"
        )

    if vulnerability_score >= 50:

        warning_conditions.append(
            "Elevated population vulnerability"
        )

    if mortality_risk_score >= 40:

        warning_conditions.append(
            "Elevated mortality risk"
        )

    if hospitalization_risk_score >= 40:

        warning_conditions.append(
            "Elevated hospitalization risk"
        )

    if thermal_stress_score >= 40:

        warning_conditions.append(
            "Elevated thermal stress"
        )

    if risk_trend == "RISING":

        warning_conditions.append(
            "Heat risk is rising"
        )

    # =====================================================
    # WATCH CONDITIONS
    # =====================================================

    watch_conditions = []

    if heat_risk_score >= 25:

        watch_conditions.append(
            "Moderate heat risk"
        )

    if vulnerability_score >= 25:

        watch_conditions.append(
            "Population vulnerability detected"
        )

    if risk_trend == "PEAKING":

        watch_conditions.append(
            "Heat risk expected to peak"
        )

    # =====================================================
    # DETERMINE ALERT LEVEL
    # =====================================================

    if critical_conditions:

        alert_level = "CRITICAL"

        alert_type = "danger"

        alert_icon = "🔥"

        alert_title = (
            "Critical Heat Emergency"
        )

        alert_message = (
            "Severe heat-health conditions "
            "require immediate intervention."
        )

        priority = "IMMEDIATE"

        reasons = critical_conditions

    elif danger_conditions:

        alert_level = "DANGER"

        alert_type = "danger"

        alert_icon = "🚨"

        alert_title = (
            "High Heat Alert"
        )

        alert_message = (
            "High heat-health risk detected. "
            "Priority protective measures are recommended."
        )

        priority = "HIGH"

        reasons = danger_conditions

    elif warning_conditions:

        alert_level = "WARNING"

        alert_type = "warning"

        alert_icon = "⚠️"

        alert_title = (
            "Heat Health Warning"
        )

        alert_message = (
            "Elevated heat-health risk detected. "
            "Continue monitoring and activate preventive measures."
        )

        priority = "MEDIUM"

        reasons = warning_conditions

    elif watch_conditions:

        alert_level = "WATCH"

        alert_type = "watch"

        alert_icon = "👀"

        alert_title = (
            "Heat Watch"
        )

        alert_message = (
            "Moderate heat conditions detected. "
            "Continue monitoring local conditions."
        )

        priority = "LOW"

        reasons = watch_conditions

    else:

        alert_level = "SAFE"

        alert_type = "safe"

        alert_icon = "✓"

        alert_title = (
            "Heat Conditions Stable"
        )

        alert_message = (
            "No immediate high-risk heat condition detected."
        )

        priority = "NORMAL"

        reasons = [
            "Current heat-health indicators remain within lower-risk ranges."
        ]

    # =====================================================
    # RECOMMENDED ACTION
    # =====================================================

    if alert_level == "CRITICAL":

        recommended_action = (
            "Activate emergency heat-response measures, "
            "prioritize vulnerable populations, and "
            "prepare health and cooling resources."
        )

    elif alert_level == "DANGER":

        recommended_action = (
            "Prioritize vulnerable communities, "
            "increase cooling and water availability, "
            "and restrict prolonged outdoor exposure."
        )

    elif alert_level == "WARNING":

        recommended_action = (
            "Increase monitoring, communicate heat-safety "
            "guidance, and prepare preventive measures."
        )

    elif alert_level == "WATCH":

        recommended_action = (
            "Continue monitoring heat conditions and "
            "maintain access to water and shaded areas."
        )

    else:

        recommended_action = (
            "Maintain routine heat monitoring."
        )

    # =====================================================
    # RETURN RESULT
    # =====================================================

    return {

        "alert_level":
            alert_level,

        "alert_type":
            alert_type,

        "alert_icon":
            alert_icon,

        "alert_title":
            alert_title,

        "alert_message":
            alert_message,

        "priority":
            priority,

        "reasons":
            reasons,

        "recommended_action":
            recommended_action,

        "heatwave_detected":
            bool(heatwave_detected),

        "risk_trend":
            risk_trend,

        "escalation_level":
            escalation_level
    }