import math


def calculate_wet_bulb_temperature(
    air_temperature,
    relative_humidity
):
    """
    Estimate natural wet-bulb temperature using
    the Stull (2011) approximation.

    Inputs
    ------
    air_temperature : °C
    relative_humidity : %

    Returns
    -------
    Wet-bulb temperature in °C
    """

    rh = max(
        1.0,
        min(
            float(relative_humidity),
            100.0
        )
    )

    ta = float(
        air_temperature
    )

    wet_bulb = (
        ta
        * math.atan(
            0.151977
            * math.sqrt(
                rh + 8.313659
            )
        )
        + math.atan(
            ta + rh
        )
        - math.atan(
            rh - 1.676331
        )
        + 0.00391838
        * rh ** 1.5
        * math.atan(
            0.023101 * rh
        )
        - 4.686035
    )

    return round(
        wet_bulb,
        2
    )


def calculate_radiant_temperature(
    air_temperature,
    solar_radiation
):
    """
    Estimate radiant temperature from air temperature
    and incoming solar radiation.

    This is a prototype approximation.

    A physically rigorous outdoor WBGT calculation
    should use globe temperature or mean radiant
    temperature from a validated radiation model.
    """

    ta = float(
        air_temperature
    )

    radiation = max(
        0.0,
        float(solar_radiation)
    )

    # Normalize radiation around strong daytime
    # solar exposure.
    radiation_factor = min(
        radiation / 1000.0,
        1.5
    )

    radiant_temperature = (
        ta
        + 12.0 * radiation_factor
    )

    return round(
        radiant_temperature,
        2
    )


def calculate_wind_adjustment(
    wind_speed
):
    """
    Estimate cooling influence of wind.

    This is used as a small adjustment in the
    prototype WBGT estimation.
    """

    wind = max(
        0.0,
        float(wind_speed)
    )

    # Limit the adjustment so that extremely high
    # wind values cannot dominate the calculation.

    adjustment = min(
        2.0,
        wind * 0.10
    )

    return adjustment


def calculate_wbgt(
    air_temperature,
    relative_humidity,
    wind_speed,
    solar_radiation
):
    """
    Estimate outdoor WBGT.

    Inputs
    ------
    air_temperature : °C
    relative_humidity : %
    wind_speed : m/s
    solar_radiation : W/m²

    Returns
    -------
    Estimated WBGT in °C.

    IMPORTANT
    ---------
    This is a prototype estimate.

    A full outdoor WBGT calculation should use
    validated globe temperature / mean radiant
    temperature calculations and environmental
    measurements.
    """

    # -------------------------------------------------
    # Wet-bulb temperature
    # -------------------------------------------------

    wet_bulb = calculate_wet_bulb_temperature(
        air_temperature,
        relative_humidity
    )

    # -------------------------------------------------
    # Radiant temperature
    # -------------------------------------------------

    radiant_temperature = calculate_radiant_temperature(
        air_temperature,
        solar_radiation
    )

    # -------------------------------------------------
    # Outdoor WBGT approximation
    # -------------------------------------------------

    wbgt = (
        0.7 * wet_bulb
        + 0.2 * radiant_temperature
        + 0.1 * air_temperature
    )

    # -------------------------------------------------
    # Small wind-cooling adjustment
    # -------------------------------------------------

    wind_adjustment = calculate_wind_adjustment(
        wind_speed
    )

    wbgt -= wind_adjustment

    return round(
        wbgt,
        2
    )


def calculate_thermal_stress(
    air_temperature,
    relative_humidity,
    wind_speed,
    solar_radiation,
    heat_index
):
    """
    Calculate normalized Human Thermal Stress Index.

    Score
    -----
    0 - 100

    Components
    ----------
    WBGT
    Heat Index
    Humidity
    Solar Radiation
    Wind Cooling
    """

    # =================================================
    # WBGT
    # =================================================

    wbgt = calculate_wbgt(
        air_temperature=air_temperature,
        relative_humidity=relative_humidity,
        wind_speed=wind_speed,
        solar_radiation=solar_radiation
    )

    # =================================================
    # WBGT SCORE
    # =================================================

    if wbgt < 18:

        wbgt_score = 10

    elif wbgt < 23:

        wbgt_score = 25

    elif wbgt < 28:

        wbgt_score = 50

    elif wbgt < 31:

        wbgt_score = 75

    else:

        wbgt_score = 95

    # =================================================
    # HEAT INDEX SCORE
    # =================================================

    if heat_index < 27:

        heat_index_score = 10

    elif heat_index < 32:

        heat_index_score = 30

    elif heat_index < 41:

        heat_index_score = 60

    elif heat_index < 54:

        heat_index_score = 80

    else:

        heat_index_score = 95

    # =================================================
    # HUMIDITY SCORE
    # =================================================

    humidity_score = (
        (float(relative_humidity) - 40.0)
        * 1.2
    )

    humidity_score = max(
        0.0,
        min(
            100.0,
            humidity_score
        )
    )

    # =================================================
    # SOLAR RADIATION SCORE
    # =================================================

    radiation = max(
        0.0,
        float(solar_radiation)
    )

    radiation_score = (
        radiation / 800.0
    ) * 100.0

    radiation_score = max(
        0.0,
        min(
            100.0,
            radiation_score
        )
    )

    # =================================================
    # WIND COOLING
    # =================================================

    wind = max(
        0.0,
        float(wind_speed)
    )

    wind_cooling = min(
        20.0,
        wind * 2.0
    )

    # =================================================
    # FINAL THERMAL STRESS SCORE
    # =================================================

    score = (
        0.40 * wbgt_score
        + 0.25 * heat_index_score
        + 0.15 * humidity_score
        + 0.20 * radiation_score
        - wind_cooling
    )

    score = max(
        0.0,
        min(
            100.0,
            score
        )
    )

    score = round(
        score,
        2
    )

    # =================================================
    # CLASSIFICATION
    # =================================================

    if score < 25:

        level = "Low"

    elif score < 50:

        level = "Moderate"

    elif score < 75:

        level = "High"

    else:

        level = "Very High"

    # =================================================
    # RETURN
    # =================================================

    return {

        "wbgt": wbgt,

        "thermal_stress_score": score,

        "thermal_stress_level": level
    }