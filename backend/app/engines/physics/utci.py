from pythermalcomfort.models import utci


def estimate_mean_radiant_temperature(
    air_temperature,
    solar_radiation
):
    """
    Estimate Mean Radiant Temperature (MRT)
    from air temperature and solar radiation.

    This is a prototype approximation.

    A physically rigorous MRT calculation would
    require additional radiation geometry and
    environmental measurements.
    """

    ta = float(
        air_temperature
    )

    radiation = max(
        0.0,
        float(solar_radiation)
    )

    # Normalize incoming solar radiation.
    radiation_factor = min(
        radiation / 1000.0,
        1.5
    )

    # Prototype radiant heating contribution.
    mrt = (
        ta
        + 12.0 * radiation_factor
    )

    return round(
        mrt,
        2
    )


def calculate_utci(
    air_temperature,
    mean_radiant_temperature,
    wind_speed,
    relative_humidity
):
    """
    Calculate Universal Thermal Climate Index (UTCI).

    Parameters
    ----------
    air_temperature : °C
    mean_radiant_temperature : °C
    wind_speed : m/s
    relative_humidity : %

    Returns
    -------
    dict
        UTCI value and thermal stress category.
    """

    ta = float(
        air_temperature
    )

    tmrt = float(
        mean_radiant_temperature
    )

    wind = float(
        wind_speed
    )

    rh = float(
        relative_humidity
    )

    # -------------------------------------------------
    # Input validation
    # -------------------------------------------------

    if not -50 <= ta <= 50:

        raise ValueError(
            "Air temperature is outside "
            "the valid UTCI range."
        )

    if not 0 <= rh <= 100:

        raise ValueError(
            "Relative humidity must be "
            "between 0 and 100%."
        )

    # UTCI validity range for wind speed.
    wind = max(
        0.5,
        min(
            wind,
            17.0
        )
    )

    # -------------------------------------------------
    # MRT validation
    # -------------------------------------------------

    if tmrt < ta - 30:

        raise ValueError(
            "Mean radiant temperature is below "
            "the valid UTCI range."
        )

    if tmrt > ta + 70:

        raise ValueError(
            "Mean radiant temperature is above "
            "the valid UTCI range."
        )

    # -------------------------------------------------
    # UTCI calculation
    # -------------------------------------------------

    result = utci(
        tdb=ta,
        tr=tmrt,
        v=wind,
        rh=rh,
        units="SI",
        limit_inputs=True,
        round_output=True
    )

    utci_value = result.utci

    stress_category = result.stress_category

    try:

        utci_value = float(
            utci_value
        )

    except (
        TypeError,
        ValueError
    ):

        raise ValueError(
            "UTCI calculation returned "
            "an invalid value."
        )

    # -------------------------------------------------
    # Final result
    # -------------------------------------------------

    return {

        "utci": round(
            utci_value,
            1
        ),

        "utci_level": str(
            stress_category
        )
    }