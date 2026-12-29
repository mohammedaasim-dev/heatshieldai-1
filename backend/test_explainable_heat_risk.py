from app.engines.intelligence.explainable_heat_risk import (
    calculate_explainable_heat_risk
)


result = calculate_explainable_heat_risk(
    heat_risk_score=35.65,
    vulnerability_score=68.16,
    thermal_stress_score=16.04,
    heat_index=29.5,
    wbgt=24.5,
    utci=27.5,
    elderly_exposure_score=37,
    outdoor_worker_exposure_score=9
)

print(result)