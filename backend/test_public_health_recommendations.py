from app.engines.intelligence.public_health_recommendations import (
    generate_public_health_recommendations
)


result = generate_public_health_recommendations(
    heat_risk_score=34.08,
    heat_risk_level="Moderate",

    vulnerability_score=68.16,
    vulnerability_level="High",

    elderly_exposure_score=37.0,
    elderly_exposure_level="Moderate",

    outdoor_worker_exposure_score=9.1,
    outdoor_worker_exposure_level="Low",

    thermal_stress_score=16.28,
    thermal_stress_level="Low",

    hospitalization_risk_score=36.98,
    hospitalization_risk_level="Moderate",

    population_at_risk_percent=41.56,

    cooling_priority_score=40.98,
    cooling_priority_level="Moderate"
)

print(result)