# =========================================================
# HOSPITALIZATION RISK
# =========================================================


def calculate_hospitalization_risk(
    heat_risk_score,
    vulnerability_score,
    elderly_exposure_score,
    outdoor_worker_exposure_score,
    thermal_stress_score
):
    """
    Calculate a prototype Heat-Related Hospitalization
    Risk Index.

    Score:
        0 - 100

    IMPORTANT:
        This is a relative hospitalization-risk index
        for the HeatShieldAI prototype.

        It is NOT a medical prediction, clinical model,
        or actual probability of hospitalization.

    Components:
        Heat hazard
        Population vulnerability
        Elderly exposure
        Outdoor-worker exposure
        Thermal stress
    """

    # =====================================================
    # INPUT VALIDATION
    # =====================================================

    heat_risk = max(
        0.0,
        min(
            100.0,
            float(heat_risk_score)
        )
    )

    vulnerability = max(
        0.0,
        min(
            100.0,
            float(vulnerability_score)
        )
    )

    elderly = max(
        0.0,
        min(
            100.0,
            float(elderly_exposure_score)
        )
    )

    outdoor_worker = max(
        0.0,
        min(
            100.0,
            float(outdoor_worker_exposure_score)
        )
    )

    thermal_stress = max(
        0.0,
        min(
            100.0,
            float(thermal_stress_score)
        )
    )

    # =====================================================
    # HOSPITALIZATION RISK SCORE
    # =====================================================

    hospitalization_risk_score = (
        0.30 * heat_risk
        + 0.25 * vulnerability
        + 0.15 * elderly
        + 0.10 * outdoor_worker
        + 0.20 * thermal_stress
    )

    hospitalization_risk_score = max(
        0.0,
        min(
            100.0,
            hospitalization_risk_score
        )
    )

    hospitalization_risk_score = round(
        hospitalization_risk_score,
        2
    )

    # =====================================================
    # CLASSIFICATION
    # =====================================================

    if hospitalization_risk_score < 25:

        hospitalization_risk_level = "Low"

    elif hospitalization_risk_score < 50:

        hospitalization_risk_level = "Moderate"

    elif hospitalization_risk_score < 75:

        hospitalization_risk_level = "High"

    else:

        hospitalization_risk_level = "Very High"

    # =====================================================
    # RETURN
    # =====================================================

    return {
        "hospitalization_risk_score":
            hospitalization_risk_score,

        "hospitalization_risk_level":
            hospitalization_risk_level
    }