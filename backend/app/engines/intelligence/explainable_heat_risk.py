# =========================================================
# EXPLAINABLE HEAT RISK
# =========================================================


def _get_risk_level(score):
    """
    Convert a 0-100 score into a readable risk level.
    """

    score = float(score)

    if score < 25:
        return "Low"
    elif score < 50:
        return "Moderate"
    elif score < 75:
        return "High"
    else:
        return "Very High"


def calculate_explainable_heat_risk(
    heat_risk_score,
    vulnerability_score,
    thermal_stress_score,
    heat_index,
    wbgt,
    utci,
    elderly_exposure_score,
    outdoor_worker_exposure_score
):
    """
    Generate a human-readable explanation of the
    current heat-risk score.

    This is an explainability layer only.
    It does NOT modify the heat-risk calculation.
    """

    factors = [
        {
            "name": "Population vulnerability",
            "score": float(vulnerability_score),
            "level": _get_risk_level(vulnerability_score)
        },
        {
            "name": "Thermal stress",
            "score": float(thermal_stress_score),
            "level": _get_risk_level(thermal_stress_score)
        },
        {
            "name": "Heat Index",
            "score": float(heat_index),
            "level": _get_risk_level(
                min(float(heat_index) * 2, 100)
            )
        },
        {
            "name": "WBGT",
            "score": float(wbgt),
            "level": _get_risk_level(
                min(float(wbgt) * 2.5, 100)
            )
        },
        {
            "name": "UTCI",
            "score": float(utci),
            "level": _get_risk_level(
                min(float(utci) * 2.5, 100)
            )
        },
        {
            "name": "Elderly exposure",
            "score": float(elderly_exposure_score),
            "level": _get_risk_level(elderly_exposure_score)
        },
        {
            "name": "Outdoor worker exposure",
            "score": float(outdoor_worker_exposure_score),
            "level": _get_risk_level(
                outdoor_worker_exposure_score
            )
        }
    ]

    # Rank factors from highest to lowest contribution.
    factors = sorted(
        factors,
        key=lambda item: item["score"],
        reverse=True
    )

    top_factors = factors[:4]

    main_contributors = [
        {
            "factor": factor["name"],
            "score": round(factor["score"], 2),
            "level": factor["level"]
        }
        for factor in top_factors
    ]

    strongest = top_factors[0]["name"]

    if len(top_factors) >= 2:
        second_strongest = top_factors[1]["name"]

        primary_reason = (
            f"{strongest} combined with "
            f"elevated {second_strongest.lower()}."
        )
    else:
        primary_reason = (
            f"{strongest} is the main contributor "
            "to the current heat risk."
        )

    return {
        "heat_risk_score": round(
            float(heat_risk_score),
            2
        ),
        "heat_risk_level": _get_risk_level(
            heat_risk_score
        ),
        "main_contributors": main_contributors,
        "primary_reason": primary_reason
    }