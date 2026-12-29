# =========================================================
# HEATSHIELD AI - ALERT ESCALATION INTELLIGENCE
# =========================================================


def _safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _normalise_level(value):
    return str(value or "SAFE").strip().upper()


def calculate_alert_escalation(
    alert_level,
    heat_risk_score,
    vulnerability_score,
    mortality_risk_score,
    hospitalization_risk_score,
    thermal_stress_score,
    population_at_risk_percent,
    action_priority_score,
    risk_trend,
    risk_change,
    escalation_level,
    heatwave_detected,
    heatwave_severity,
):
    """Create a structured escalation pathway for the unified alert."""

    level = _normalise_level(alert_level)
    trend = _normalise_level(risk_trend)
    forecast_escalation = _normalise_level(escalation_level)
    severity = str(heatwave_severity or "None").strip().lower()

    heat = _safe_float(heat_risk_score)
    vulnerability = _safe_float(vulnerability_score)
    mortality = _safe_float(mortality_risk_score)
    hospitalization = _safe_float(hospitalization_risk_score)
    thermal = _safe_float(thermal_stress_score)
    population_at_risk = _safe_float(population_at_risk_percent)
    action_priority = _safe_float(action_priority_score)
    change = _safe_float(risk_change)

    triggered_by = []

    if heat >= 60:
        triggered_by.append("High heat-risk score")
    elif heat >= 40:
        triggered_by.append("Elevated heat-risk score")

    if vulnerability >= 60:
        triggered_by.append("High population vulnerability")

    if mortality >= 60:
        triggered_by.append("High mortality risk")
    elif mortality >= 40:
        triggered_by.append("Moderate-to-high mortality risk")

    if hospitalization >= 60:
        triggered_by.append("High hospitalization risk")
    elif hospitalization >= 40:
        triggered_by.append("Moderate-to-high hospitalization risk")

    if thermal >= 60:
        triggered_by.append("High thermal stress")

    if population_at_risk >= 60:
        triggered_by.append("High population-at-risk exposure")
    elif population_at_risk >= 40:
        triggered_by.append("Elevated population-at-risk exposure")

    if action_priority >= 60:
        triggered_by.append("High action priority")

    if change >= 10 or trend in {"RISING", "UPWARD", "INCREASING"}:
        triggered_by.append("Increasing forecast heat risk")

    if forecast_escalation not in {"NONE", "STABLE", "LOW", "SAFE"}:
        triggered_by.append("Forecast risk escalation")

    if heatwave_detected:
        triggered_by.append(
            f"Heatwave detected ({heatwave_severity})"
        )

    if not triggered_by:
        triggered_by.append("No immediate escalation trigger")

    if level == "CRITICAL":
        status = "EMERGENCY"
        authority_action = (
            "Activate emergency heat-health response and coordinate "
            "healthcare, cooling and public-safety resources."
        )
        next_level_trigger = "Already at the highest alert level."

    elif level == "DANGER":
        status = "ESCALATE_NOW"
        authority_action = (
            "Activate heat-health response, prepare cooling facilities "
            "and increase healthcare readiness."
        )
        next_level_trigger = (
            "Escalate to CRITICAL if heat risk reaches 75, severe heatwave "
            "conditions develop, or health-risk indicators become critical."
        )

    elif level == "WARNING":
        if heat >= 60 or mortality >= 60 or hospitalization >= 60 or thermal >= 60:
            status = "ESCALATE_NOW"
        elif change >= 5 or trend in {"RISING", "UPWARD", "INCREASING"} or forecast_escalation in {"MODERATE", "HIGH", "CRITICAL"}:
            status = "PREPARE"
        else:
            status = "MONITOR"

        authority_action = (
            "Increase monitoring, communicate heat-safety guidance and "
            "prepare preventive measures."
        )
        next_level_trigger = (
            "Escalate toward DANGER if heat risk reaches 60, forecast risk "
            "rises significantly, or health-risk indicators intensify."
        )

    elif level == "WATCH":
        status = "PREPARE" if change >= 5 or trend in {"RISING", "UPWARD", "INCREASING"} else "MONITOR"
        authority_action = (
            "Monitor vulnerable populations and prepare targeted preventive measures."
        )
        next_level_trigger = (
            "Escalate toward WARNING if heat risk or health-impact indicators "
            "increase substantially."
        )

    else:
        status = "MONITOR"
        authority_action = "Continue routine heat-risk monitoring and preparedness."
        next_level_trigger = (
            "Escalate toward WATCH if heat risk or vulnerable-population "
            "exposure begins to increase."
        )

    return {
        "alert_level": level,
        "escalation_status": status,
        "triggered_by": triggered_by,
        "authority_action": authority_action,
        "next_level_trigger": next_level_trigger,
        "forecast_context": {
            "risk_trend": risk_trend,
            "risk_change": round(change, 2),
            "forecast_escalation_level": escalation_level,
            "heatwave_detected": bool(heatwave_detected),
            "heatwave_severity": heatwave_severity,
        },
    }
