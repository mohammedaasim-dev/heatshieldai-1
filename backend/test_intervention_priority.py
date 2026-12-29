from app.engines.intelligence.intervention_priority import (
    calculate_intervention_priority
)


result = calculate_intervention_priority(
    heat_risk_score=72,
    vulnerability_score=81,
    hospitalization_risk_score=70,
    elderly_exposure_score=76,
    outdoor_worker_exposure_score=65,
    thermal_stress_score=60
)

print(result)