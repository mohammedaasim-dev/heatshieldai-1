# =========================================================
# ADVANCED PUBLIC HEALTH RECOMMENDATIONS
# =========================================================


def generate_public_health_recommendations(
    heat_risk_score,
    heat_risk_level,
    vulnerability_score,
    vulnerability_level,
    elderly_exposure_score,
    elderly_exposure_level,
    outdoor_worker_exposure_score,
    outdoor_worker_exposure_level,
    thermal_stress_score,
    thermal_stress_level,
    hospitalization_risk_score,
    hospitalization_risk_level,
    population_at_risk_percent,
    cooling_priority_score,
    cooling_priority_level
):
    """
    Generate targeted public-health recommendations
    based on the current HeatShieldAI risk profile.

    This is a decision-support recommendation engine.
    It is NOT medical advice or a clinical decision system.
    """

    general_public = []
    elderly = []
    outdoor_workers = []
    community = []
    priority_actions = []

    # =====================================================
    # GENERAL PUBLIC
    # =====================================================

    if heat_risk_score >= 50:
        general_public.append(
            "Avoid prolonged outdoor exposure during periods of high heat."
        )

    elif heat_risk_score >= 25:
        general_public.append(
            "Monitor heat conditions and reduce unnecessary heat exposure."
        )

    else:
        general_public.append(
            "Continue normal activities while monitoring changing heat conditions."
        )

    if thermal_stress_score >= 40:
        general_public.append(
            "Increase hydration and take frequent cooling breaks."
        )

    if hospitalization_risk_score >= 40:
        general_public.append(
            "Pay attention to heat-related symptoms and seek medical assistance "
            "if serious symptoms develop."
        )

    # =====================================================
    # ELDERLY / VULNERABLE POPULATION
    # =====================================================

    if elderly_exposure_score >= 50:
        elderly.append(
            "Check on elderly residents regularly during periods of elevated heat."
        )

        elderly.append(
            "Ensure elderly residents have access to drinking water and cool spaces."
        )

    elif elderly_exposure_score >= 25:
        elderly.append(
            "Give additional attention to elderly residents during hot periods."
        )

    if vulnerability_score >= 50:
        elderly.append(
            "Prioritize vulnerable residents for heat-safety communication."
        )

    # =====================================================
    # OUTDOOR WORKERS
    # =====================================================

    if outdoor_worker_exposure_score >= 60:
        outdoor_workers.append(
            "Avoid strenuous outdoor work during peak heat periods."
        )

        outdoor_workers.append(
            "Provide frequent rest breaks, drinking water and shaded recovery areas."
        )

    elif outdoor_worker_exposure_score >= 25:
        outdoor_workers.append(
            "Schedule regular hydration and rest breaks for outdoor workers."
        )

    else:
        outdoor_workers.append(
            "Continue monitoring outdoor heat exposure conditions."
        )

    if thermal_stress_score >= 40:
        outdoor_workers.append(
            "Increase cooling breaks when thermal stress becomes elevated."
        )

    # =====================================================
    # COMMUNITY / LOCAL AUTHORITY
    # =====================================================

    if cooling_priority_score >= 75:
        community.append(
            "Prioritize high-capacity cooling interventions in the affected area."
        )

    elif cooling_priority_score >= 50:
        community.append(
            "Prepare cooling facilities and community heat-relief measures."
        )

    elif cooling_priority_score >= 25:
        community.append(
            "Maintain access to shaded areas, drinking water and green spaces."
        )

    if vulnerability_score >= 60:
        community.append(
            "Prioritize shade and green-cover interventions in vulnerable areas."
        )

    if population_at_risk_percent >= 50:
        community.append(
            "Prepare targeted outreach for populations exposed to elevated heat risk."
        )

    # =====================================================
    # PRIORITY ACTIONS
    # =====================================================

    if heat_risk_score >= 75:
        priority_actions.append(
            "Activate high-level heat-risk response measures."
        )

    elif heat_risk_score >= 50:
        priority_actions.append(
            "Increase heat-risk monitoring and preparedness."
        )

    elif heat_risk_score >= 25:
        priority_actions.append(
            "Continue preventive heat-risk monitoring."
        )

    if vulnerability_score >= 60:
        priority_actions.append(
            "Prioritize vulnerable populations and high-density areas."
        )

    if elderly_exposure_score >= 50:
        priority_actions.append(
            "Increase elderly welfare checks."
        )

    if outdoor_worker_exposure_score >= 60:
        priority_actions.append(
            "Implement additional outdoor-worker protection measures."
        )

    if hospitalization_risk_score >= 50:
        priority_actions.append(
            "Strengthen health-system preparedness for heat-related cases."
        )

    if population_at_risk_percent >= 50:
        priority_actions.append(
            "Prioritize locations with high population exposure."
        )

    if not priority_actions:
        priority_actions.append(
            "Maintain routine heat monitoring and preventive measures."
        )

    # =====================================================
    # SUMMARY
    # =====================================================

    return {
        "general_public": general_public,
        "elderly": elderly,
        "outdoor_workers": outdoor_workers,
        "community": community,
        "priority_actions": priority_actions
    }