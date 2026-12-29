import ee
from app.cache import (
    get_cache,
    set_cache,
)


# =========================================================
# CONFIGURATION
# =========================================================

WORLDPOP_AGE_SEX_COLLECTION = (
    "WorldPop/GP/100m/pop_age_sex"
)

DEFAULT_YEAR = 2020

SCALE = 100

DEMOGRAPHICS_CACHE_TTL = 30 * 24 * 60 * 60


# =========================================================
# GET AGE/SEX IMAGE
# =========================================================

def get_age_sex_image(
    point,
    year=DEFAULT_YEAR
):
    """
    Get the WorldPop age/sex image covering
    the requested location.

    WorldPop's age/sex product provides
    population estimates by age and sex.
    """

    collection = (
        ee.ImageCollection(
            WORLDPOP_AGE_SEX_COLLECTION
        )
        .filter(
            ee.Filter.eq(
                "year",
                year
            )
        )
        .filterBounds(
            point
        )
    )

    count = collection.size().getInfo()

    if count == 0:
        raise ValueError(
            f"No WorldPop age/sex data available "
            f"for year {year} at this location."
        )

    return ee.Image(
        collection.first()
    )


# =========================================================
# INSPECT AVAILABLE BANDS
# =========================================================

def get_age_sex_bands(
    point,
    year=DEFAULT_YEAR
):
    """
    Return available age/sex bands.

    This is useful for verifying the exact
    demographic categories supplied by the
    Earth Engine dataset.
    """

    image = get_age_sex_image(
        point,
        year
    )

    return image.bandNames().getInfo()


# =========================================================
# GET DEMOGRAPHIC VALUES
# =========================================================

def get_demographic_values(
    point,
    year=DEFAULT_YEAR
):
    """
    Extract all age/sex population values
    at the requested location.

    Demographic data is relatively static, so
    the calculated result is cached.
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
        f"demographics:"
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
            f"[DEMOGRAPHICS CACHE HIT] {cache_key}"
        )

        return cached_value

    # -----------------------------------------------------
    # CACHE MISS
    # -----------------------------------------------------

    print(
        f"[DEMOGRAPHICS CACHE MISS] {cache_key}"
    )

    image = get_age_sex_image(
        point,
        year
    )

    bands = image.bandNames()

    values = (
        image
        .select(bands)
        .reduceRegion(
            reducer=ee.Reducer.first(),
            geometry=point,
            scale=SCALE,
            maxPixels=1_000_000
        )
        .getInfo()
    )

    if not values:
        raise ValueError(
            "No demographic values could be "
            "calculated at the requested location."
        )

    # -----------------------------------------------------
    # SAVE TO CACHE
    # -----------------------------------------------------

    set_cache(
        cache_key,
        values,
        DEMOGRAPHICS_CACHE_TTL
    )

    return values