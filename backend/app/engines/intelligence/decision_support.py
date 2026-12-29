# =========================================================
# HEATSHIELD AI - DECISION SUPPORT / ACTION PLANNING ENGINE
# =========================================================

def _level(score):
    score = float(score or 0)

    if score >= 75:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 40:
        return "Moderate"
    return "Low"


def calculate_action_plan(
    heat_risk_score,
    heat_risk_level,
    vulnerability_score,
    elderly_exposure_score,
    outdoor_worker_exposure_score,
    mortality_risk_score,
    hospitalization_risk_score,
    thermal_stress_score,
    population_at_risk_percent,
    cooling_intervention_score,
    recommended_intervention,
    alert_level=None,
    heatwave_detected=False,
):
    """
    Convert HeatShield AI risk indicators into an operational
    decision-support plan.

    This engine does not replace the existing risk models.
    It translates their outputs into prioritized actions.
    """

    heat = float(heat_risk_score or 0)
    vulnerability = float(vulnerability_score or 0)
    elderly = float(elderly_exposure_score or 0)
    workers = float(outdoor_worker_exposure_score or 0)
    mortality = float(mortality_risk_score or 0)
    hospitalization = float(hospitalization_risk_score or 0)
    thermal = float(thermal_stress_score or 0)
    population = float(population_at_risk_percent or 0)
    cooling = float(cooling_intervention_score or 0)

    actions = []
    priority_actions = []
    monitoring = []
    target_groups = []

    # -----------------------------------------------------
    # IMMEDIATE PUBLIC-HEALTH ACTIONS
    # -----------------------------------------------------

    if heat >= 75 or thermal >= 75 or mortality >= 75:
        priority_actions.append(
            "Activate high-priority heat-health response measures."
        )
    elif heat >= 60 or thermal >= 60 or mortality >= 60:
        priority_actions.append(
            "Increase heat-health monitoring and preventive response."
        )
    elif heat >= 40 or thermal >= 40:
        priority_actions.append(
            "Maintain preventive heat-risk monitoring."
        )
    else:
        priority_actions.append(
            "Continue routine heat-risk monitoring."
        )

    # -----------------------------------------------------
    # VULNERABLE POPULATIONS
    # -----------------------------------------------------

    if vulnerability >= 60:
        target_groups.append("Vulnerable residents")

        actions.append(
            "Prioritize heat-safety communication for vulnerable residents."
        )

    if elderly >= 60:
        target_groups.append("Elderly residents")

        actions.append(
            "Prioritize elderly residents for welfare checks and cooling support."
        )

    if workers >= 60:
        target_groups.append("Outdoor workers")

        actions.append(
            "Strengthen outdoor-worker heat protection, rest and hydration measures."
        )

    # -----------------------------------------------------
    # HEALTHCARE PREPAREDNESS
    # -----------------------------------------------------

    if hospitalization >= 60:
        actions.append(
            "Prepare healthcare facilities for increased heat-related admissions."
        )

    elif hospitalization >= 40:
        actions.append(
            "Increase readiness for potential heat-related healthcare demand."
        )

    if mortality >= 60:
        actions.append(
            "Escalate public-health surveillance for heat-related health impacts."
        )

    # -----------------------------------------------------
    # POPULATION AT RISK
    # -----------------------------------------------------

    if population >= 75:
        actions.append(
            "Prioritize high-population-risk areas for targeted intervention."
        )
    elif population >= 50:
        actions.append(
            "Prioritize population-at-risk areas for preventive outreach."
        )

    # -----------------------------------------------------
    # COOLING / INFRASTRUCTURE
    # -----------------------------------------------------

    if recommended_intervention:
        actions.append(
            f"Prioritize recommended intervention: {recommended_intervention}."
        )

    if cooling >= 60:
        priority_actions.append(
            "Deploy high-priority cooling interventions in the affected area."
        )
    elif cooling >= 40:
        priority_actions.append(
            "Prepare targeted cooling and shade interventions."
        )

    # -----------------------------------------------------
    # HEATWAVE
    # -----------------------------------------------------

    if heatwave_detected:
        priority_actions.append(
            "Activate heatwave response protocols and increase monitoring frequency."
        )

    # -----------------------------------------------------
    # MONITORING
    # -----------------------------------------------------

    monitoring.append(
        "Monitor heat-risk score, thermal stress and weather conditions."
    )

    if mortality >= 40 or hospitalization >= 40:
        monitoring.append(
            "Monitor heat-related health impacts and healthcare demand."
        )

    if vulnerability >= 60 or elderly >= 60:
        monitoring.append(
            "Monitor vulnerable-population exposure."
        )

    if workers >= 60:
        monitoring.append(
            "Monitor outdoor-worker exposure during peak heat periods."
        )

    # -----------------------------------------------------
    # REMOVE DUPLICATES
    # -----------------------------------------------------

    def unique(items):
        return list(dict.fromkeys(items))

    actions = unique(actions)
    priority_actions = unique(priority_actions)
    monitoring = unique(monitoring)
    target_groups = unique(target_groups)

    # -----------------------------------------------------
    # OVERALL ACTION PRIORITY
    # -----------------------------------------------------

    action_score = (
        heat * 0.25
        + vulnerability * 0.20
        + hospitalization * 0.15
        + mortality * 0.15
        + population * 0.10
        + cooling * 0.10
        + thermal * 0.05
    )

    action_score = round(
        max(0, min(100, action_score)),
        2
    )

    return {
        "action_priority_score": action_score,
        "action_priority_level": _level(action_score),
        "alert_level": alert_level,
        "heatwave_response_required": bool(heatwave_detected),
        "target_groups": target_groups,
        "priority_actions": priority_actions,
        "recommended_actions": actions,
        "monitoring_actions": monitoring,
        "recommended_intervention": recommended_intervention,
        "risk_summary": {
            "heat_risk": {
                "score": round(heat, 2),
                "level": heat_risk_level
            },
            "vulnerability": {
                "score": round(vulnerability, 2),
                "level": _level(vulnerability)
            },
            "thermal_stress": {
                "score": round(thermal, 2),
                "level": _level(thermal)
            },
            "population_at_risk_percent": round(population, 2)
        }
    }
