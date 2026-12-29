def calculate_outdoor_worker_exposure(
    air_temperature,
    heat_index,
    wbgt,
    solar_radiation,
    wind_speed
):
    """
    Calculate an Outdoor Worker Heat Exposure Score.

    Score:
        0 - 100

    This is an environmental exposure score.
    It does NOT represent the actual number of
    outdoor workers in the area.

    Components:
        - Air temperature
        - Heat Index
        - WBGT
        - Solar radiation
        - Wind cooling
    """

    # =====================================================
    # INPUT VALIDATION
    # =====================================================

    temperature = float(air_temperature)
    heat_index = float(heat_index)
    wbgt = float(wbgt)
    solar = max(
        0.0,
        float(solar_radiation)
    )
    wind = max(
        0.0,
        float(wind_speed)
    )

    # =====================================================
    # AIR TEMPERATURE SCORE
    # =====================================================

    if temperature < 25:

        temperature_score = 10

    elif temperature < 30:

        temperature_score = 30

    elif temperature < 35:

        temperature_score = 60

    elif temperature < 40:

        temperature_score = 80

    else:

        temperature_score = 100

    # =====================================================
    # HEAT INDEX SCORE
    # =====================================================

    if heat_index < 27:

        heat_index_score = 10

    elif heat_index < 32:

        heat_index_score = 30

    elif heat_index < 41:

        heat_index_score = 60

    elif heat_index < 54:

        heat_index_score = 80

    else:

        heat_index_score = 100

    # =====================================================
    # WBGT SCORE
    # =====================================================

    if wbgt < 18:

        wbgt_score = 10

    elif wbgt < 23:

        wbgt_score = 30

    elif wbgt < 28:

        wbgt_score = 60

    elif wbgt < 31:

        wbgt_score = 80

    else:

        wbgt_score = 100

    # =====================================================
    # SOLAR RADIATION SCORE
    # =====================================================

    radiation_score = (
        solar / 1000.0
    ) * 100.0

    radiation_score = max(
        0.0,
        min(
            100.0,
            radiation_score
        )
    )

    # =====================================================
    # WIND COOLING
    # =====================================================

    wind_cooling = min(
        20.0,
        wind * 2.0
    )

    # =====================================================
    # FINAL EXPOSURE SCORE
    # =====================================================

    exposure_score = (
        0.15 * temperature_score
        + 0.25 * heat_index_score
        + 0.35 * wbgt_score
        + 0.25 * radiation_score
        - wind_cooling
    )

    exposure_score = max(
        0.0,
        min(
            100.0,
            exposure_score
        )
    )

    exposure_score = round(
        exposure_score,
        2
    )

    # =====================================================
    # CLASSIFICATION
    # =====================================================

    if exposure_score < 25:

        exposure_level = "Low"

    elif exposure_score < 50:

        exposure_level = "Moderate"

    elif exposure_score < 75:

        exposure_level = "High"

    else:

        exposure_level = "Very High"

    # =====================================================
    # RETURN
    # =====================================================

    return {

        "temperature_score": round(
            temperature_score,
            2
        ),

        "heat_index_score": round(
            heat_index_score,
            2
        ),

        "wbgt_score": round(
            wbgt_score,
            2
        ),

        "radiation_score": round(
            radiation_score,
            2
        ),

        "wind_cooling": round(
            wind_cooling,
            2
        ),

        "outdoor_worker_exposure_score":
            exposure_score,

        "outdoor_worker_exposure_level":
            exposure_level
    }