# =========================================================
# HISTORICAL HEAT ANOMALY ENGINE
# =========================================================


def calculate_historical_heat_anomaly(
    current_temperature,
    historical_average_temperature
):
    """
    Calculate the temperature anomaly relative to
    historical average conditions.

    This is a prototype anomaly index for HeatShieldAI.

    It does NOT represent an official climate anomaly
    product or climate-normal calculation.
    """

    # INPUT VALIDATION
    current_temperature = float(current_temperature)
    historical_average_temperature = float(
        historical_average_temperature
    )

    # TEMPERATURE ANOMALY
    temperature_anomaly = (
        current_temperature
        - historical_average_temperature
    )

    temperature_anomaly = round(
        temperature_anomaly,
        2
    )

    # ANOMALY PERCENTAGE
    if historical_average_temperature != 0:
        temperature_anomaly_percent = (
            temperature_anomaly
            / abs(historical_average_temperature)
        ) * 100
    else:
        temperature_anomaly_percent = 0.0

    temperature_anomaly_percent = round(
        temperature_anomaly_percent,
        2
    )

    # CLASSIFICATION
    absolute_anomaly = abs(
        temperature_anomaly
    )

    if absolute_anomaly < 1:
        anomaly_level = "Normal"

    elif absolute_anomaly < 2:
        anomaly_level = "Moderate"

    elif absolute_anomaly < 4:
        anomaly_level = "High"

    else:
        anomaly_level = "Extreme"

    return {
        "current_temperature": round(
            current_temperature,
            2
        ),

        "historical_average_temperature": round(
            historical_average_temperature,
            2
        ),

        "temperature_anomaly": temperature_anomaly,

        "temperature_anomaly_percent":
            temperature_anomaly_percent,

        "anomaly_level": anomaly_level
    }   