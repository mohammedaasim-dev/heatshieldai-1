from app.engines.intelligence.cooling_intervention import (
    calculate_cooling_intervention_priority
)


result = calculate_cooling_intervention_priority(
    heat_risk_score=34.05,
    vulnerability_score=68.16,
    population_at_risk_percent=41.49,
    hospitalization_risk_score=36.92,
    elderly_exposure_score=37,
    outdoor_worker_exposure_score=9.04,
    thermal_stress_score=16.04
)

print(result)