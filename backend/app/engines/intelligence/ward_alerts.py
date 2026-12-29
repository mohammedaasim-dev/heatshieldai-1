# =========================================================
# WARD RISK RANKING + ALERT ENGINE
# =========================================================

import json
import os


WARD_DATA_FILE = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../data/wards/bengaluru_ward_risk.json"
    )
)


def load_ward_data():
    """
    Load previously processed ward-risk data.
    """

    if not os.path.exists(WARD_DATA_FILE):
        raise FileNotFoundError(
            "Ward risk data file was not found."
        )

    with open(WARD_DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def calculate_ward_alert(ward):
    """
    Convert ward risk and supporting risk indicators
    into an operational heat alert level.
    """

    ward_risk = float(ward.get("ward_risk_score", 0))
    heat_risk = float(ward.get("heat_risk_score", 0))
    vulnerability = float(ward.get("vulnerability_score", 0))
    mortality = float(ward.get("mortality_risk_score", 0))

    reasons = []

    # -----------------------------------------------------
    # CRITICAL
    # -----------------------------------------------------

    if (
        ward_risk >= 75
        or heat_risk >= 75
        or mortality >= 75
    ):
        alert_level = "CRITICAL"
        priority = "VERY HIGH"

        if ward_risk >= 75:
            reasons.append("Very high overall ward heat risk")

        if heat_risk >= 75:
            reasons.append("Very high heat hazard")

        if mortality >= 75:
            reasons.append("Very high mortality risk")

        action = (
            "Activate emergency heat-response measures, "
            "prioritize vulnerable populations, and "
            "coordinate immediate intervention."
        )

    # -----------------------------------------------------
    # DANGER
    # -----------------------------------------------------

    elif (
        ward_risk >= 60
        or heat_risk >= 60
        or mortality >= 60
        or vulnerability >= 75
    ):
        alert_level = "DANGER"
        priority = "HIGH"

        if ward_risk >= 60:
            reasons.append("High overall ward heat risk")

        if heat_risk >= 60:
            reasons.append("High heat hazard")

        if mortality >= 60:
            reasons.append("High mortality risk")

        if vulnerability >= 75:
            reasons.append("Very high population vulnerability")

        action = (
            "Activate heat-response measures and "
            "prioritize vulnerable communities."
        )

    # -----------------------------------------------------
    # WARNING
    # -----------------------------------------------------

    elif (
        ward_risk >= 40
        or heat_risk >= 40
        or mortality >= 40
        or vulnerability >= 50
    ):
        alert_level = "WARNING"
        priority = "MEDIUM"

        if ward_risk >= 40:
            reasons.append("Elevated overall ward heat risk")

        if heat_risk >= 40:
            reasons.append("Elevated heat hazard")

        if mortality >= 40:
            reasons.append("Elevated mortality risk")

        if vulnerability >= 50:
            reasons.append("Elevated population vulnerability")

        action = (
            "Increase monitoring, communicate heat-safety "
            "guidance, and prepare preventive measures."
        )

    # -----------------------------------------------------
    # WATCH
    # -----------------------------------------------------

    elif (
        ward_risk >= 25
        or heat_risk >= 25
        or vulnerability >= 25
    ):
        alert_level = "WATCH"
        priority = "LOW"

        if ward_risk >= 25:
            reasons.append("Moderate ward heat risk")

        if heat_risk >= 25:
            reasons.append("Moderate heat hazard")

        if vulnerability >= 25:
            reasons.append("Population vulnerability requires monitoring")

        action = (
            "Continue monitoring heat conditions and "
            "maintain preventive preparedness."
        )

    # -----------------------------------------------------
    # SAFE
    # -----------------------------------------------------

    else:
        alert_level = "SAFE"
        priority = "MINIMAL"

        reasons.append("No significant heat-health risk detected")

        action = (
            "Continue routine monitoring and normal "
            "heat-safety practices."
        )

    return {
        "alert_level": alert_level,
        "priority": priority,
        "reasons": reasons,
        "recommended_action": action
    }


def rank_wards(wards):
    """
    Rank wards from highest to lowest overall risk.
    """

    ranked_wards = sorted(
        wards,
        key=lambda ward: float(
            ward.get("ward_risk_score", 0)
        ),
        reverse=True
    )

    results = []

    for rank, ward in enumerate(ranked_wards, start=1):

        alert = calculate_ward_alert(ward)

        results.append({
            "rank": rank,
            "ward_id": ward.get("ward_id"),
            "ward_name": ward.get("ward_name"),
            "corporation": ward.get("corporation"),
            "zone": ward.get("zone"),
            "centroid": ward.get("centroid"),

            "heat_risk_score": ward.get("heat_risk_score"),
            "heat_risk_level": ward.get("heat_risk_level"),

            "vulnerability_score": ward.get(
                "vulnerability_score"
            ),
            "vulnerability_level": ward.get(
                "vulnerability_level"
            ),

            "mortality_risk_score": ward.get(
                "mortality_risk_score"
            ),
            "mortality_risk_level": ward.get(
                "mortality_risk_level"
            ),

            "ward_risk_score": ward.get(
                "ward_risk_score"
            ),
            "ward_risk_level": ward.get(
                "ward_risk_level"
            ),

            "alert": alert
        })

    return results


def generate_ward_alerts(top_n=None):
    """
    Generate ranked ward risk and alert information.

    top_n:
        Optional number of highest-risk wards to return.
    """

    data = load_ward_data()

    wards = data.get("wards", [])

    if not wards:
        return {
            "total_wards": data.get("total_wards", 0),
            "processed_wards": 0,
            "failed_wards": data.get("failed", 0),
            "wards": [],
            "summary": {}
        }

    ranked_wards = rank_wards(wards)

    # -----------------------------------------------------
    # SUMMARY
    # -----------------------------------------------------

    summary = {
        "critical": 0,
        "danger": 0,
        "warning": 0,
        "watch": 0,
        "safe": 0
    }

    for ward in ranked_wards:

        level = ward["alert"]["alert_level"].lower()

        if level in summary:
            summary[level] += 1

    # -----------------------------------------------------
    # TOP N
    # -----------------------------------------------------

    if top_n is not None:
        ranked_wards = ranked_wards[:top_n]

    return {
        "total_wards": data.get("total_wards", 0),
        "processed_wards": data.get(
            "successful",
            len(wards)
        ),
        "failed_wards": data.get("failed", 0),

        "returned_wards": len(ranked_wards),

        "summary": summary,

        "wards": ranked_wards
    }