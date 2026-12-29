def calculate_tree_priority(
    ndvi,
    surface_temperature,
    uhii,
    land_cover
):
    """
    Calculate tree plantation priority score from 0 to 100.
    """

    # Low NDVI = higher plantation priority
    ndvi_score = 1 - min(max(ndvi, 0), 1)

    # Higher surface temperature = higher priority
    temperature_score = min(
        max((surface_temperature - 20) / 40, 0),
        1
    )

    # Higher UHII = higher priority
    uhii_score = min(
        max(uhii / 5, 0),
        1
    )

    # Built-up areas get higher priority
    if land_cover == "Built-up":
        land_cover_score = 1.0
    else:
        land_cover_score = 0.3

    priority = (
        0.35 * ndvi_score
        + 0.30 * temperature_score
        + 0.20 * uhii_score
        + 0.15 * land_cover_score
    )

    priority_score = round(priority * 100, 2)

    if priority_score < 20:
        priority_level = "Low"
    elif priority_score < 40:
        priority_level = "Moderate"
    elif priority_score < 60:
        priority_level = "High"
    elif priority_score < 80:
        priority_level = "Very High"
    else:
        priority_level = "Extreme"

    return {
        "tree_priority_score": priority_score,
        "tree_priority_level": priority_level
    }


if __name__ == "__main__":

    result = calculate_tree_priority(
        ndvi=0.108,
        surface_temperature=30.63,
        uhii=1.25,
        land_cover="Built-up"
    )

    print(result)