import ee

from app.cache import (
    get_cache,
    set_cache,
)

WORLDPOP_COLLECTION = "WorldPop/GP/100m/pop"
WORLDPOP_DEFAULT_YEAR = 2020
WORLDPOP_SCALE = 100
WORLDPOP_COUNTRY = "IND"

POPULATION_CACHE_TTL = 30 * 24 * 60 * 60


def get_worldpop_image(point, year=WORLDPOP_DEFAULT_YEAR):
    """
    Get the WorldPop population image for India and the requested year.
    """

    collection = (
        ee.ImageCollection(WORLDPOP_COLLECTION)
        .filter(ee.Filter.eq("year", year))
        .filter(ee.Filter.eq("country", "IND"))
        .filterBounds(point)
    )

    count = collection.size().getInfo()

    if count == 0:
        raise ValueError(
            f"No WorldPop population data available for India "
            f"for year {year} at the requested location."
        )

    return ee.Image(collection.first()).select("population")


def get_population(point, year=WORLDPOP_DEFAULT_YEAR):
    """
    Get population for the requested location.
    """

    image = get_worldpop_image(point, year)

    result = (
        image.reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=WORLDPOP_SCALE,
            maxPixels=1_000_000,
        )
        .getInfo()
    )

    population = result.get("population")

    if population is None:
        raise ValueError(
            "WorldPop population value could not be calculated "
            "at the requested location."
        )

    return round(float(population), 2)


def get_population_density(point, year=WORLDPOP_DEFAULT_YEAR):
    """
    Calculate population density in people per km².
    """

    image = get_worldpop_image(point, year)

    population_result = (
        image.reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=WORLDPOP_SCALE,
            maxPixels=1_000_000,
        )
        .getInfo()
    )

    population = population_result.get("population")

    if population is None:
        raise ValueError(
            "WorldPop population value could not be calculated."
        )

    area_result = (
        ee.Image.pixelArea()
        .reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=WORLDPOP_SCALE,
            maxPixels=1_000_000,
        )
        .getInfo()
    )

    pixel_area_m2 = area_result.get("area")

    if pixel_area_m2 is None:
        raise ValueError(
            "Population pixel area could not be calculated."
        )

    pixel_area_km2 = float(pixel_area_m2) / 1_000_000

    if pixel_area_km2 <= 0:
        raise ValueError(
            "Population pixel area is invalid."
        )

    population_density = float(population) / pixel_area_km2

    return round(population_density, 2)


def get_population_features(
    point,
    year=WORLDPOP_DEFAULT_YEAR
):
    """
    Return all WorldPop population features.

    Population data is relatively static, so the
    calculated result is cached to avoid repeating
    expensive Earth Engine requests.
    """

    coordinates = point.coordinates().getInfo()

    longitude = round(
        coordinates[0],
        4
    )

    latitude = round(
        coordinates[1],
        4
    )

    cache_key = (
        f"population:"
        f"{latitude}:"
        f"{longitude}:"
        f"{year}"
    )

    # -----------------------------------------------------
    # CACHE HIT
    # -----------------------------------------------------

    cached_value = get_cache(
        cache_key
    )

    if cached_value is not None:

        print(
            f"[POPULATION CACHE HIT] {cache_key}"
        )

        return cached_value

    # -----------------------------------------------------
    # CACHE MISS
    # -----------------------------------------------------

    print(
        f"[POPULATION CACHE MISS] {cache_key}"
    )

    image = get_worldpop_image(
        point,
        year
    )

    population_result = (
        image.reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=WORLDPOP_SCALE,
            maxPixels=1_000_000,
        )
        .getInfo()
    )

    population = population_result.get(
        "population"
    )

    if population is None:
        raise ValueError(
            "WorldPop population value could not be calculated "
            "at the requested location."
        )

    area_result = (
        ee.Image.pixelArea()
        .reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=WORLDPOP_SCALE,
            maxPixels=1_000_000,
        )
        .getInfo()
    )

    pixel_area_m2 = area_result.get(
        "area"
    )

    if pixel_area_m2 is None:
        raise ValueError(
            "Population pixel area could not be calculated."
        )

    pixel_area_km2 = (
        float(pixel_area_m2)
        / 1_000_000
    )

    if pixel_area_km2 <= 0:
        raise ValueError(
            "Population pixel area is invalid."
        )

    population_density = (
        float(population)
        / pixel_area_km2
    )

    result = {
        "population":
            round(
                float(population),
                2
            ),

        "population_density":
            round(
                population_density,
                2
            ),

        "population_year":
            year,

        "population_source":
            "WorldPop",
    }

    # -----------------------------------------------------
    # SAVE TO CACHE
    # -----------------------------------------------------

    set_cache(
        cache_key,
        result,
        POPULATION_CACHE_TTL
    )

    return result