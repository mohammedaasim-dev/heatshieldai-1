from app.engines.intelligence.population_at_risk import calculate_population_at_risk


result = calculate_population_at_risk(
    population=100000,
    heat_risk_score=60,
    vulnerability_score=70,
    thermal_stress_score=50
)

print(result)