import ee


ERA5_DATASET = "ECMWF/ERA5_LAND/DAILY_AGGR"
ERA5_SCALE = 11132


def _get_collection(point, date):
    start_date = ee.Date(date)
    end_date = start_date.advance(1, "day")

    return (
        ee.ImageCollection(ERA5_DATASET)
        .filterDate(start_date, end_date)
        .filterBounds(point)
    )


def _get_weather_value(image, band, point):
    value = image.select(band).reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point,
        scale=ERA5_SCALE,
        bestEffort=True,
    ).get(band).getInfo()

    if value is None:
        raise ValueError(f"No ERA5 value returned for band '{band}'.")

    return value


def get_era5_weather_features(point, date):
    """Return daily ERA5-Land weather features for a point and date."""
    collection = _get_collection(point, date)
    image = collection.mean()

    temperature = _get_weather_value(
        image,
        "temperature_2m",
        point,
    ) - 273.15
    dew_point = _get_weather_value(
        image,
        "dewpoint_temperature_2m",
        point,
    ) - 273.15
    precipitation = _get_weather_value(
        image,
        "total_precipitation_sum",
        point,
    ) * 1000
    solar_radiation = _get_weather_value(
        image,
        "surface_solar_radiation_downwards_sum",
        point,
    )

    return {
        "air_temperature": round(temperature, 2),
        "dew_point": round(dew_point, 2),
        "wind_speed": 0.0,
        "total_precipitation": round(precipitation, 2),
        "solar_radiation": round(solar_radiation, 2),
    }


def get_era5_air_temperature(point, date):
    """Return the daily ERA5-Land air temperature in Celsius."""
    return get_era5_weather_features(point, date)["air_temperature"]


def get_era5_historical_average_temperature(
    point,
    date,
    years=5
):
    """
    Calculate the historical average temperature for
    the same calendar date across previous years.

    Example:
        date = 2026-09-09
        years = 5

    The function checks:
        2025-09-09
        2024-09-09
        2023-09-09
        2022-09-09
        2021-09-09

    and returns their average temperature.

    Temperature is returned in Celsius.
    """

    target_date = ee.Date(date)

    target_year = int(
        target_date.get("year").getInfo()
    )

    month = int(
        target_date.get("month").getInfo()
    )

    day = int(
        target_date.get("day").getInfo()
    )

    historical_temperatures = []

    for year_offset in range(1, years + 1):

        historical_year = (
            target_year - year_offset
        )

        historical_date = (
            f"{historical_year:04d}-"
            f"{month:02d}-"
            f"{day:02d}"
        )

        try:

            collection = _get_collection(
                point,
                historical_date
            )

            image = collection.mean()

            result = image.select(
                "temperature_2m"
            ).reduceRegion(
                reducer=ee.Reducer.mean(),
                geometry=point,
                scale=ERA5_SCALE
            )

            value = result.get(
                "temperature_2m"
            ).getInfo()

            if value is not None:

                temperature_celsius = (
                    value - 273.15
                )

                historical_temperatures.append(
                    temperature_celsius
                )

        except Exception as error:

            print(
                f"Skipping ERA5 historical date "
                f"{historical_date}: {error}"
            )

    if not historical_temperatures:

        raise ValueError(
            "No historical ERA5 temperature data "
            "available for anomaly calculation."
        )

    historical_average = (
        sum(historical_temperatures)
        / len(historical_temperatures)
    )

    return round(
        historical_average,
        2
    )