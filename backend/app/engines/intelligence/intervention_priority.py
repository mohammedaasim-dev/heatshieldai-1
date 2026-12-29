# =========================================================
# INTERVENTION PRIORITY ENGINE
# =========================================================


def calculate_intervention_priority(
    heat_risk_score,
    vulnerability_score,
    hospitalization_risk_score,
    elderly_exposure_score,
    outdoor_worker_exposure_score,
    thermal_stress_score
):
    """
    Calculate an Intervention Priority Score.

    Score:
        0 - 100

    IMPORTANT:
        This is an operational prioritization index
        for the HeatShieldAI prototype.

        It is NOT a medical prediction and does not
        represent probability of harm or hospitalization.

    Components:
        - Heat risk
        - Population vulnerability
        - Hospitalization risk
        - Elderly exposure
        - Outdoor-worker exposure
        - Thermal stress
    """

    # -----------------------------------------------------
    # INPUT VALIDATION
    # -----------------------------------------------------

    heat_risk = max(
        0.0,
        min(100.0, float(heat_risk_score))
    )

    vulnerability = max(
        0.0,
        min(100.0, float(vulnerability_score))
    )

    hospitalization = max(
        0.0,
        min(100.0, float(hospitalization_risk_score))
    )

    elderly = max(
        0.0,
        min(100.0, float(elderly_exposure_score))
    )

    outdoor_worker = max(
        0.0,
        min(100.0, float(outdoor_worker_exposure_score))
    )

    thermal_stress = max(
        0.0,
        min(100.0, float(thermal_stress_score))
    )

    # -----------------------------------------------------
    # INTERVENTION PRIORITY SCORE
    # -----------------------------------------------------

    intervention_priority_score = (
        0.25 * heat_risk
        + 0.20 * vulnerability
        + 0.20 * hospitalization
        + 0.15 * elderly
        + 0.10 * outdoor_worker
        + 0.10 * thermal_stress
    )

    intervention_priority_score = max(
        0.0,
        min(100.0, intervention_priority_score)
    )

    intervention_priority_score = round(
        intervention_priority_score,
        2
    )

    # -----------------------------------------------------
    # PRIORITY LEVEL
    # -----------------------------------------------------

    if intervention_priority_score < 25:
        intervention_priority_level = "Low"

    elif intervention_priority_score < 50:
        intervention_priority_level = "Moderate"

    elif intervention_priority_score < 75:
        intervention_priority_level = "High"

    else:
        intervention_priority_level = "Critical"

    # -----------------------------------------------------
    # RECOMMENDED ACTIONS
    # -----------------------------------------------------

    if intervention_priority_level == "Low":

        recommended_actions = [
            "Continue routine heat-risk monitoring"
        ]

    elif intervention_priority_level == "Moderate":

        recommended_actions = [
            "Increase heat-risk monitoring",
            "Communicate heat-safety guidance",
            "Prepare preventive measures"
        ]

    elif intervention_priority_level == "High":

        recommended_actions = [
            "Issue heat-health advisory",
            "Protect vulnerable populations",
            "Increase healthcare preparedness",
            "Review cooling-center readiness"
        ]

    else:

        recommended_actions = [
            "Activate emergency heat-response measures",
            "Open or activate cooling centers",
            "Prioritize elderly and vulnerable populations",
            "Protect outdoor workers",
            "Increase healthcare preparedness",
            "Issue public heat warning"
        ]

    # -----------------------------------------------------
    # RETURN RESULT
    # -----------------------------------------------------

    return {
        "intervention_priority_score":
            intervention_priority_score,

        "intervention_priority_level":
            intervention_priority_level,

        "recommended_actions":
            recommended_actions
    }