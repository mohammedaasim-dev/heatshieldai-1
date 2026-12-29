def calculate_mortality_risk(
    heat_risk_score,
    vulnerability_score,
    elderly_exposure_score,
    outdoor_worker_exposure_score
):
    """
    Calculate a prototype Heat-Related Mortality Risk Index.

    Score:
        0 - 100

    IMPORTANT:
        This is a relative risk index for the HeatShield AI
        prototype. It is NOT a statistical probability of
        death and should not be interpreted as an actual
        mortality prediction.

    Components:
        Heat hazard
        Population vulnerability
        Elderly exposure
        Outdoor-worker exposure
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

    # =====================================================
    # MORTALITY RISK SCORE
    # =====================================================

    mortality_risk_score = (
        0.40 * heat_risk
        + 0.30 * vulnerability
        + 0.15 * elderly
        + 0.15 * outdoor_worker
    )

    mortality_risk_score = max(
        0.0,
        min(
            100.0,
            mortality_risk_score
        )
    )

    mortality_risk_score = round(
        mortality_risk_score,
        2
    )

    # =====================================================
    # CLASSIFICATION
    # =====================================================

    if mortality_risk_score < 25:

        mortality_risk_level = "Low"

    elif mortality_risk_score < 50:

        mortality_risk_level = "Moderate"

    elif mortality_risk_score < 75:

        mortality_risk_level = "High"

    else:

        mortality_risk_level = "Very High"

    # =====================================================
    # RETURN
    # =====================================================

    return {
        "mortality_risk_score":
            mortality_risk_score,

        "mortality_risk_level":
            mortality_risk_level
    }