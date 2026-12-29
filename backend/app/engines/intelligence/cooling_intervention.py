# =========================================================
# COOLING / INTERVENTION PRIORITY
# =========================================================


def calculate_cooling_intervention_priority(
    heat_risk_score,
    vulnerability_score,
    population_at_risk_percent,
    hospitalization_risk_score,
    elderly_exposure_score,
    outdoor_worker_exposure_score,
    thermal_stress_score
):
    """
    Calculate a prototype Cooling / Heat-Relief
    Intervention Priority Index.

    Score:
        0 - 100

    This is a decision-support score for the
    HeatShieldAI prototype.

    It is NOT a medical prediction or an actual
    measure of health outcomes.

    Components:
        - Heat risk
        - Vulnerability
        - Population at risk
        - Hospitalization risk
        - Elderly exposure
        - Outdoor worker exposure
        - Thermal stress
    """

    # =====================================================
    # NORMALIZE INPUTS
    # =====================================================

    heat_risk = float(heat_risk_score) / 100
    vulnerability = float(vulnerability_score) / 100
    population_at_risk = float(population_at_risk_percent) / 100
    hospitalization = float(hospitalization_risk_score) / 100
    elderly = float(elderly_exposure_score) / 100
    outdoor_worker = float(outdoor_worker_exposure_score) / 100
    thermal_stress = float(thermal_stress_score) / 100


    # =====================================================
    # PRIORITY CALCULATION
    # =====================================================

    priority_factor = (
        0.25 * heat_risk
        + 0.20 * vulnerability
        + 0.20 * population_at_risk
        + 0.15 * hospitalization
        + 0.10 * elderly
        + 0.05 * outdoor_worker
        + 0.05 * thermal_stress
    )

    cooling_priority_score = priority_factor * 100


    # =====================================================
    # PRIORITY LEVEL
    # =====================================================

    if cooling_priority_score < 25:
        cooling_priority_level = "Low"

    elif cooling_priority_score < 50:
        cooling_priority_level = "Moderate"

    elif cooling_priority_score < 75:
        cooling_priority_level = "High"

    else:
        cooling_priority_level = "Very High"


    # =====================================================
    # INTERVENTION SELECTION
    # =====================================================

    if population_at_risk_percent >= 75:

        recommended_intervention = "Cooling Center"

        intervention_reason = (
            "Very high population exposure"
        )

    elif elderly_exposure_score >= 60:

        recommended_intervention = "Cooling Center"

        intervention_reason = (
            "High elderly population exposure"
        )

    elif outdoor_worker_exposure_score >= 60:

        recommended_intervention = "Worker Rest Area"

        intervention_reason = (
            "High outdoor worker exposure"
        )

    elif thermal_stress_score >= 60:

        recommended_intervention = "Drinking Water Station"

        intervention_reason = (
            "High thermal stress"
        )

    elif vulnerability_score >= 60:

        recommended_intervention = "Shade / Green Cover"

        intervention_reason = (
            "High population vulnerability"
        )

    else:

        recommended_intervention = "Heat Monitoring"

        intervention_reason = (
            "General heat-risk monitoring"
        )


    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {

        "cooling_priority_score":
            round(cooling_priority_score, 2),

        "cooling_priority_level":
            cooling_priority_level,

        "recommended_intervention":
            recommended_intervention,

        "intervention_reason":
            intervention_reason

    }