import ee


PROJECT_ID = "heatshieldai"

LATITUDE = 12.97194
LONGITUDE = 77.59369

YEAR = 2020


ee.Initialize(
    project=PROJECT_ID
)


point = ee.Geometry.Point([
    LONGITUDE,
    LATITUDE
])


print()
print("==============================")
print("WORLDPOP DIAGNOSTIC")
print("==============================")


# =========================================================
# COLLECTION
# =========================================================

collection = (
    ee.ImageCollection(
        "WorldPop/GP/100m/pop"
    )
    .filter(
        ee.Filter.eq(
            "year",
            YEAR
        )
    )
)


print()
print(
    "Collection size:",
    collection.size().getInfo()
)


# =========================================================
# IMAGE
# =========================================================

if collection.size().getInfo() == 0:

    raise ValueError(
        f"No WorldPop images found for {YEAR}"
    )


image = ee.Image(
    collection.first()
)


print()
print("Image information:")
print(
    image.getInfo()["id"]
)


# =========================================================
# IMAGE PROPERTIES
# =========================================================

print()
print("Image properties:")

properties = image.toDictionary(
    [
        "year",
        "country",
        "system:index"
    ]
).getInfo()


print(properties)


# =========================================================
# BAND INFORMATION
# =========================================================

print()
print("Bands:")

print(
    image.bandNames().getInfo()
)


# =========================================================
# POINT VALUE
# =========================================================

print()
print("Point population value:")


point_value = image.select(
    "population"
).reduceRegion(
    reducer=ee.Reducer.first(),
    geometry=point,
    scale=100,
    maxPixels=1000000
).getInfo()


print(point_value)


# =========================================================
# SMALL BUFFER
# =========================================================

print()
print("Population around point:")


buffer = point.buffer(
    500
)


buffer_value = image.select(
    "population"
).reduceRegion(
    reducer=ee.Reducer.mean(),
    geometry=buffer,
    scale=100,
    maxPixels=1000000
).getInfo()


print(buffer_value)


# =========================================================
# SAMPLE
# =========================================================

print()
print("Sampling nearby pixels:")


samples = image.select(
    "population"
).sample(
    region=buffer,
    scale=100,
    numPixels=20,
    geometries=True
).getInfo()


print(
    "Number of samples:",
    len(samples["features"])
)


for feature in samples["features"]:

    print(
        feature["properties"]
    )


print()
print("==============================")
print("DIAGNOSTIC COMPLETED")
print("==============================")