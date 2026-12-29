def generate_recommendations(
    heat_risk_level,
    ndvi,
    surface_temperature,
    uhii,
    tree_priority_level,
    wind_speed,
    total_precipitation
):
    """
    Generate explainable heat mitigation recommendations
    based on environmental conditions.
    """

    recommendations = []

    # -------------------------
    # Heat Risk
    # -------------------------

    if heat_risk_level in ["High", "Very High", "Extreme"]:
        recommendations.append(
            "Prioritize immediate heat mitigation measures in this area."
        )

    elif heat_risk_level == "Moderate":
        recommendations.append(
            "Monitor heat conditions and implement preventive cooling measures."
        )

    # -------------------------
    # Vegetation
    # -------------------------

    if ndvi < 0.2:
        recommendations.append(
            "Increase tree and vegetation coverage."
        )

    elif ndvi < 0.4:
        recommendations.append(
            "Improve existing green spaces and increase vegetation density."
        )

    # -------------------------
    # Tree Plantation
    # -------------------------

    if tree_priority_level in ["Very High", "Extreme"]:
        recommendations.append(
            "Prioritize this location for tree plantation."
        )

    elif tree_priority_level == "High":
        recommendations.append(
            "Consider additional tree plantation and roadside greenery."
        )

    # -------------------------
    # Surface Temperature
    # -------------------------

    if surface_temperature >= 35:
        recommendations.append(
            "Use cool roofs, reflective surfaces, and heat-resistant materials."
        )

    elif surface_temperature >= 30:
        recommendations.append(
            "Consider reflective surfaces and cool-roof interventions."
        )

    # -------------------------
    # Urban Heat Island
    # -------------------------

    if uhii >= 3:
        recommendations.append(
            "Reduce urban heat accumulation through green infrastructure and reflective surfaces."
        )

    elif uhii >= 1:
        recommendations.append(
            "Increase vegetation and cooling infrastructure to reduce urban heat accumulation."
        )

    # -------------------------
    # Wind
    # -------------------------

    if wind_speed < 2:
        recommendations.append(
            "Improve natural ventilation through open spaces and connected green corridors."
        )

    # -------------------------
    # Precipitation
    # -------------------------

    if total_precipitation < 1:
        recommendations.append(
            "Maintain adequate water availability for vegetation and public cooling facilities."
        )

    # -------------------------
    # Default
    # -------------------------

    if not recommendations:
        recommendations.append(
            "Continue monitoring environmental conditions and maintain existing green infrastructure."
        )

    return recommendations


if __name__ == "__main__":

    result = generate_recommendations(
        heat_risk_level="Moderate",
        ndvi=0.151,
        surface_temperature=23.66,
        uhii=0.74,
        tree_priority_level="High",
        wind_speed=4.56,
        total_precipitation=0.52
    )

    for recommendation in result:
        print("-", recommendation)
        