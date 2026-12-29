def normalize(value, minimum, maximum):
    return (value - minimum) / (maximum - minimum)


def normalize_features(features):

    surface_temperature = normalize(
        features["surface_temperature"],
        20,
        60
    )

    air_temperature = normalize(
        features["air_temperature"],
        15,
        45
    )

    heat_index = normalize(
        features["heat_index"],
        20,
        60
    )

    ndvi = 1 - normalize(
        features["ndvi"],
        0,
        1
    )

    wind_speed = 1 - normalize(
        features["wind_speed"],
        0,
        15
    )

    total_precipitation = 1 - normalize(
        features["total_precipitation"],
        0,
        100
    )

    if features["land_cover"] == "Built-up":
        land_cover = 1.0
    else:
        land_cover = 0.3

    return {
        "surface_temperature": surface_temperature,
        "air_temperature": air_temperature,
        "heat_index": heat_index,
        "ndvi": ndvi,
        "wind_speed": wind_speed,
        "total_precipitation": total_precipitation,
        "land_cover": land_cover
    }
def calculate_heat_risk(features):

    normalized_features = normalize_features(features)

    heat_risk = (
        0.25 * normalized_features["surface_temperature"] +
        0.20 * normalized_features["air_temperature"] +
        0.20 * normalized_features["heat_index"] +
        0.15 * normalized_features["ndvi"] +
        0.10 * normalized_features["wind_speed"] +
        0.05 * normalized_features["total_precipitation"] +
        0.05 * normalized_features["land_cover"]
    )

    heat_risk_score = round(heat_risk * 100, 2)

    heat_risk_level = classify_heat_risk(
        heat_risk_score
    )

    return {
        "heat_risk_score": heat_risk_score,
        "heat_risk_level": heat_risk_level
    }

def classify_heat_risk(score):
    """
    Classify the heat risk score.
    """

    if score < 20:
        return "Low"

    elif score < 40:
        return "Moderate"

    elif score < 60:
        return "High"

    elif score < 80:
        return "Very High"

    else:
        return "Extreme"

if __name__ == "__main__":

    features = {
        "surface_temperature": 30.63,
        "air_temperature": 22.78,
        "heat_index": 23.26,
        "ndvi": 0.108,
        "wind_speed": 4.55,
        "total_precipitation": 0.52,
        "land_cover": "Built-up"
    }

    print(calculate_heat_risk(features))