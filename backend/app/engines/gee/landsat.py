import ee

from app.cache import (
    get_cache,
    set_cache,
)


# =========================================================
# LAND COVER CLASSES
# =========================================================

LAND_COVER_CLASSES = {
    10: "Trees",
    20: "Shrubland",
    30: "Grassland",
    40: "Cropland",
    50: "Built-up",
    60: "Bare / Sparse Vegetation",
    80: "Permanent Water",
    90: "Herbaceous Wetland",
    95: "Mangroves",
    100: "Moss and Lichen",
}


# =========================================================
# LANDSAT DATASET
# =========================================================

LANDSAT_COLLECTION = (
    "LANDSAT/LC08/C02/T1_L2"
)


# =========================================================
# SATELLITE CACHE
# =========================================================

LANDSAT_CACHE_TTL = 86400  # 24 hours


# =========================================================
# GET LANDSAT COLLECTION
# =========================================================

def get_landsat_collection(
    point,
    date
):
    """
    Search for Landsat 8 Level-2 scenes around
    the requested date.

    Landsat does not provide imagery every day,
    therefore a one-year search window is used. A longer window keeps
    the live API usable when recent scenes are cloudy at the point.
    """

    target_date = ee.Date(date)

    start_date = target_date.advance(
        -365,
        "day"
    )

    end_date = target_date.advance(
        1,
        "day"
    )

    collection = (
        ee.ImageCollection(
            LANDSAT_COLLECTION
        )
        .filterBounds(point)
        .filterDate(
            start_date,
            end_date
        )
        .filter(
            ee.Filter.lt(
                "CLOUD_COVER",
                80
            )
        )
        .sort(
            "system:time_start",
            False
        )
    )

    return collection


# =========================================================
# FIND ONE VALID LANDSAT SCENE
# =========================================================

def get_valid_landsat_scene(
    point,
    date
):
    """
    Find the most recent Landsat scene containing
    valid surface-temperature pixels.

    The same scene is then used for:

    - Surface temperature
    - NDVI
    - Vegetation temperature

    Returns:

        image
        actual Landsat observation date
    """

    collection = get_landsat_collection(
        point,
        date
    )

    count = collection.size().getInfo()

    if count == 0:
        raise ValueError(
            "No Landsat imagery found within "
            "90 days of the requested date."
        )

    images = collection.toList(
        count
    )

    region = point.buffer(
        150
    )

    for i in range(count):

        image = ee.Image(
            images.get(i)
        )

        # -------------------------------------------------
        # Check thermal pixels
        # -------------------------------------------------

        thermal = (
            image
            .select("ST_B10")
            .updateMask(
                image.select("ST_B10").gt(30000)
            )
        )
        region = point.buffer(500)

        result = thermal.reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=region,
            scale=30,
            maxPixels=1e9
        )

        raw_value = result.get(
            "ST_B10"
        ).getInfo()

        if raw_value is None:
            continue

        # -------------------------------------------------
        # Convert ST_B10 to Celsius
        # -------------------------------------------------

        temperature = (
            raw_value
            * 0.00341802
            + 149
            - 273.15
        )

        # -------------------------------------------------
        # Reject invalid values
        # -------------------------------------------------

        if (
            temperature < -20
            or temperature > 70
        ):

            print(
                "Skipping invalid Landsat temperature:",
                round(
                    temperature,
                    2
                ),
                "°C"
            )

            continue

        # -------------------------------------------------
        # Actual Landsat observation date
        # -------------------------------------------------

        image_date = (
            ee.Date(
                image.get(
                    "system:time_start"
                )
            )
            .format(
                "YYYY-MM-dd"
            )
            .getInfo()
        )

        print(
            "Using Landsat scene:",
            image_date
        )

        return image, image_date

    raise ValueError(
        "No valid Landsat surface-temperature "
        "pixels found in the available search window."
    )


# =========================================================
# SURFACE TEMPERATURE
# =========================================================

def get_surface_temperature(
    point,
    date,
    image=None
):
    """
    Calculate surface temperature in Celsius.

    If image is supplied, that image is used.
    Otherwise, a valid Landsat scene is selected.
    """

    if image is None:

        image, _ = get_valid_landsat_scene(
            point,
            date
        )

    thermal = image.select(
        "ST_B10"
    )

    temperature_celsius = (
        thermal
        .multiply(
            0.00341802
        )
        .add(
            149
        )
        .subtract(
            273.15
        )
        .rename(
            "surface_temperature"
        )
    )

    result = temperature_celsius.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point.buffer(
            150
        ),
        scale=30,
        maxPixels=1e9
    )

    value = result.get(
        "surface_temperature"
    ).getInfo()

    if value is None:
        raise ValueError(
            "Surface temperature could not "
            "be calculated."
        )

    if (
        value < -20
        or value > 70
    ):
        raise ValueError(
            "Invalid surface temperature calculated."
        )

    return round(
        value,
        2
    )


# =========================================================
# NDVI
# =========================================================

def get_ndvi(
    point,
    date,
    image=None
):
    """
    Calculate NDVI.

    Uses the same Landsat scene as surface
    temperature when an image is supplied.
    """

    if image is None:

        image, _ = get_valid_landsat_scene(
            point,
            date
        )

    ndvi = (
        image
        .normalizedDifference(
            [
                "SR_B5",
                "SR_B4"
            ]
        )
        .rename(
            "NDVI"
        )
    )

    result = ndvi.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=point.buffer(
            150
        ),
        scale=30,
        maxPixels=1e9
    )

    value = result.get(
        "NDVI"
    ).getInfo()

    if value is None:
        raise ValueError(
            "NDVI could not be calculated."
        )

    return round(
        value,
        3
    )


# =========================================================
# LAND COVER
# =========================================================

def get_land_cover(
    point
):
    """
    Get ESA WorldCover land-cover class.
    """

    worldcover = (
        ee.ImageCollection(
            "ESA/WorldCover/v200"
        )
        .first()
    )

    land_cover = (
        worldcover
        .select(
            "Map"
        )
    )

    result = land_cover.reduceRegion(
        reducer=ee.Reducer.first(),
        geometry=point,
        scale=10,
        maxPixels=1e9
    )

    code = result.get(
        "Map"
    ).getInfo()

    return LAND_COVER_CLASSES.get(
        code,
        "Unknown"
    )


# =========================================================
# VEGETATION TEMPERATURE
# =========================================================

def get_nearby_vegetation_temperature(
    point,
    date,
    image=None
):
    """
    Calculate average surface temperature of
    vegetated pixels within 5 km.

    Vegetation:

        NDVI > 0.3

    Uses the same Landsat scene as LST and NDVI.
    """

    if image is None:

        image, _ = get_valid_landsat_scene(
            point,
            date
        )

    buffer = point.buffer(
        5000
    )

    # -----------------------------------------------------
    # NDVI
    # -----------------------------------------------------

    ndvi = (
        image
        .normalizedDifference(
            [
                "SR_B5",
                "SR_B4"
            ]
        )
        .rename(
            "NDVI"
        )
    )

    vegetation_mask = ndvi.gt(
        0.3
    )

    # -----------------------------------------------------
    # Surface temperature
    # -----------------------------------------------------

    thermal = image.select(
        "ST_B10"
    )

    temperature_celsius = (
        thermal
        .multiply(
            0.00341802
        )
        .add(
            149
        )
        .subtract(
            273.15
        )
        .rename(
            "vegetation_temperature"
        )
    )

    # -----------------------------------------------------
    # Apply vegetation mask
    # -----------------------------------------------------

    vegetation_temperature = (
        temperature_celsius
        .updateMask(
            vegetation_mask
        )
    )

    # -----------------------------------------------------
    # Calculate mean
    # -----------------------------------------------------

    result = vegetation_temperature.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=buffer,
        scale=30,
        maxPixels=1e9
    )

    value = result.get(
        "vegetation_temperature"
    ).getInfo()

    if value is None:
        raise ValueError(
            "No suitable vegetated pixels found "
            "within 5 km."
        )

    # -----------------------------------------------------
    # Reject invalid result
    # -----------------------------------------------------

    if (
        value < -20
        or value > 70
    ):
        raise ValueError(
            "Invalid vegetation temperature calculated."
        )

    return round(
        value,
        2
    )


# =========================================================
# GET ALL SATELLITE FEATURES
# =========================================================

def get_landsat_features(
    point,
    date
):
    """
    Calculate all Landsat-derived features using
    ONE valid Landsat scene.

    Satellite result is cached for 24 hours.

    Returns:

        surface_temperature
        ndvi
        vegetation_temperature
        satellite_date
    """

    # -----------------------------------------------------
    # Coordinates for cache key
    # -----------------------------------------------------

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
        f"landsat:"
        f"{latitude}:"
        f"{longitude}:"
        f"{date}"
    )

    # -----------------------------------------------------
    # Check cache
    # -----------------------------------------------------

    cached_features = get_cache(
        cache_key
    )

    if cached_features is not None:

        print(
            f"[LANDSAT CACHE HIT] {cache_key}"
        )

        return cached_features

    print(
        f"[LANDSAT CACHE MISS] {cache_key}"
    )

    # -----------------------------------------------------
    # Find ONE valid scene
    # -----------------------------------------------------

    image, satellite_date = (
        get_valid_landsat_scene(
            point,
            date
        )
    )

    # -----------------------------------------------------
    # Surface temperature
    # -----------------------------------------------------

    surface_temperature = (
        get_surface_temperature(
            point,
            date,
            image
        )
    )

    # -----------------------------------------------------
    # NDVI
    # -----------------------------------------------------

    ndvi = get_ndvi(
        point,
        date,
        image
    )

    # -----------------------------------------------------
    # Vegetation temperature
    # -----------------------------------------------------

    vegetation_temperature = (
        get_nearby_vegetation_temperature(
            point,
            date,
            image
        )
    )

    # -----------------------------------------------------
    # Final satellite result
    # -----------------------------------------------------

    satellite_features = {

        "surface_temperature":
            surface_temperature,

        "ndvi":
            ndvi,

        "vegetation_temperature":
            vegetation_temperature,

        "satellite_date":
            satellite_date,
    }

    # -----------------------------------------------------
    # Save to cache
    # -----------------------------------------------------

    set_cache(
        cache_key,
        satellite_features,
        LANDSAT_CACHE_TTL
    )

    return satellite_features