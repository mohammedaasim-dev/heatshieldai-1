def calculate_population_at_risk(
    population,
    heat_risk_score,
    vulnerability_score,
    thermal_stress_score
):

    population = float(population)
    heat_risk_score = float(heat_risk_score)
    vulnerability_score = float(vulnerability_score)
    thermal_stress_score = float(thermal_stress_score)

    heat_risk = heat_risk_score / 100
    vulnerability = vulnerability_score / 100
    thermal_stress = thermal_stress_score / 100

    exposure_factor = (
        0.40 * heat_risk
        + 0.35 * vulnerability
        + 0.25 * thermal_stress
    )

    population_risk_score = exposure_factor * 100

    population_at_risk = population * exposure_factor

    population_at_risk_percent = (
        exposure_factor * 100
        if population > 0
        else 0.0
    )

    if population < 0:
        raise ValueError("population must be non-negative")

    if population_risk_score < 25:
        population_risk_level = "Low"
    elif population_risk_score < 50:
        population_risk_level = "Moderate"
    elif population_risk_score < 75:
        population_risk_level = "High"
    else:
        population_risk_level = "Very High"

    return {
        "population": round(population, 2),
        "population_at_risk": round(population_at_risk, 2),
        "population_at_risk_percent": round(population_at_risk_percent, 2),
        "population_risk_score": round(population_risk_score, 2),
        "population_risk_level": population_risk_level
    }