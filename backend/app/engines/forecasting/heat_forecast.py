from app.engines.physics.heat_index import (
    calculate_heat_index
)

from app.engines.physics.thermal_stress import (
    calculate_thermal_stress
)

from app.engines.physics.utci import (
    calculate_utci,
    estimate_mean_radiant_temperature
)


# =========================================================
# SOLAR RADIATION CONVERSION
# =========================================================

def solar_mj_to_wm2(
    solar_radiation_mj
):
    """
    Convert daily solar radiation from:

        MJ/m²/day

    to approximate average:

        W/m²
    """

    radiation = max(
        0.0,
        float(solar_radiation_mj)
    )

    watts_per_m2 = (
        radiation * 1_000_000
    ) / 86_400

    return round(
        watts_per_m2,
        2
    )


# =========================================================
# CALCULATE FORECAST HEAT METRICS
# =========================================================

def calculate_forecast_heat_metrics(
    forecast_day
):
    """
    Calculate heat-stress metrics for one
    forecast day.
    """

    air_temperature = float(
        forecast_day[
            "air_temperature_mean"
        ]
    )

    relative_humidity = float(
        forecast_day[
            "relative_humidity"
        ]
    )

    wind_speed = float(
        forecast_day[
            "wind_speed"
        ]
    )

    solar_radiation = (
        solar_mj_to_wm2(
            forecast_day[
                "solar_radiation"
            ]
        )
    )

    heat_index = calculate_heat_index(
        air_temperature,
        relative_humidity
    )

    mean_radiant_temperature = (
        estimate_mean_radiant_temperature(
            air_temperature=
                air_temperature,

            solar_radiation=
                solar_radiation
        )
    )

    utci_result = calculate_utci(
        air_temperature=
            air_temperature,

        mean_radiant_temperature=
            mean_radiant_temperature,

        wind_speed=
            wind_speed,

        relative_humidity=
            relative_humidity
    )

    thermal_stress = (
        calculate_thermal_stress(
            air_temperature=
                air_temperature,

            relative_humidity=
                relative_humidity,

            wind_speed=
                wind_speed,

            solar_radiation=
                solar_radiation,

            heat_index=
                heat_index
        )
    )

    return {

        "date":
            forecast_day[
                "date"
            ],

        "air_temperature":
            round(
                air_temperature,
                2
            ),

        "relative_humidity":
            round(
                relative_humidity,
                2
            ),

        "wind_speed":
            round(
                wind_speed,
                2
            ),

        "solar_radiation":
            round(
                solar_radiation,
                2
            ),

        "heat_index":
            heat_index,

        "wbgt":
            thermal_stress[
                "wbgt"
            ],

        "thermal_stress_score":
            thermal_stress[
                "thermal_stress_score"
            ],

        "thermal_stress_level":
            thermal_stress[
                "thermal_stress_level"
            ],

        "mean_radiant_temperature":
            mean_radiant_temperature,

        "utci":
            utci_result[
                "utci"
            ],

        "utci_level":
            utci_result[
                "utci_level"
            ]
    }


# =========================================================
# CALCULATE MULTI-DAY FORECAST
# =========================================================

def calculate_forecast_heat_metrics_for_days(
    forecast
):
    """
    Calculate future heat metrics for all
    forecast days.
    """

    results = []

    for forecast_day in forecast:

        result = (
            calculate_forecast_heat_metrics(
                forecast_day
            )
        )

        results.append(
            result
        )

    return results


# =========================================================
# CALCULATE HOURLY HEAT METRICS
# =========================================================

def calculate_hourly_heat_metrics(
    forecast_hour
):
    """
    Calculate heat-stress metrics for one
    hourly forecast point.
    """

    # -----------------------------------------------------
    # WEATHER INPUTS
    # -----------------------------------------------------

    air_temperature = float(
        forecast_hour[
            "air_temperature"
        ]
    )

    relative_humidity = float(
        forecast_hour[
            "relative_humidity"
        ]
    )

    wind_speed = float(
        forecast_hour[
            "wind_speed"
        ]
    )

    solar_radiation = max(
        0.0,
        float(
            forecast_hour[
                "solar_radiation"
            ]
        )
    )

    # -----------------------------------------------------
    # HEAT INDEX
    # -----------------------------------------------------

    heat_index = calculate_heat_index(
        air_temperature,
        relative_humidity
    )

    # -----------------------------------------------------
    # MEAN RADIANT TEMPERATURE
    # -----------------------------------------------------

    mean_radiant_temperature = (
        estimate_mean_radiant_temperature(
            air_temperature=
                air_temperature,

            solar_radiation=
                solar_radiation
        )
    )

    # -----------------------------------------------------
    # UTCI
    # -----------------------------------------------------

    utci_result = calculate_utci(
        air_temperature=
            air_temperature,

        mean_radiant_temperature=
            mean_radiant_temperature,

        wind_speed=
            wind_speed,

        relative_humidity=
            relative_humidity
    )

    # -----------------------------------------------------
    # THERMAL STRESS
    # -----------------------------------------------------

    thermal_stress = (
        calculate_thermal_stress(
            air_temperature=
                air_temperature,

            relative_humidity=
                relative_humidity,

            wind_speed=
                wind_speed,

            solar_radiation=
                solar_radiation,

            heat_index=
                heat_index
        )
    )

    # -----------------------------------------------------
    # RESULT
    # -----------------------------------------------------

    return {

        "time":
            forecast_hour[
                "time"
            ],

        "air_temperature":
            round(
                air_temperature,
                2
            ),

        "relative_humidity":
            round(
                relative_humidity,
                2
            ),

        "wind_speed":
            round(
                wind_speed,
                2
            ),

        "solar_radiation":
            round(
                solar_radiation,
                2
            ),

        "heat_index":
            heat_index,

        "wbgt":
            thermal_stress[
                "wbgt"
            ],

        "thermal_stress_score":
            thermal_stress[
                "thermal_stress_score"
            ],

        "thermal_stress_level":
            thermal_stress[
                "thermal_stress_level"
            ],

        "mean_radiant_temperature":
            mean_radiant_temperature,

        "utci":
            utci_result[
                "utci"
            ],

        "utci_level":
            utci_result[
                "utci_level"
            ]
    }


# =========================================================
# CALCULATE HOURLY FORECAST
# =========================================================

def calculate_hourly_heat_metrics_for_hours(
    forecast
):
    """
    Calculate heat metrics for every
    hourly forecast point.
    """

    results = []

    for forecast_hour in forecast:

        result = (
            calculate_hourly_heat_metrics(
                forecast_hour
            )
        )

        results.append(
            result
        )

    return results