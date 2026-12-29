import json

from shapely.geometry import shape, Point
from shapely.ops import unary_union

from app.engines.gee.wards import (
    load_wards,
    get_ward_count,
    get_ward_for_location
)


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - WARD DIAGNOSTIC")
print("==============================")


# =========================================================
# LOAD
# =========================================================

wards = load_wards()

print()
print("Number of wards:")
print(len(wards))


# =========================================================
# POINT
# =========================================================

point = Point(
    LONGITUDE,
    LATITUDE
)

print()
print("Test point:")
print(
    point.x,
    point.y
)


# =========================================================
# GEOMETRY TYPES
# =========================================================

geometry_types = set()

for feature in wards:

    geometry_data = feature.get(
        "geometry"
    )

    if geometry_data:

        geometry_types.add(
            geometry_data.get(
                "type"
            )
        )

print()
print("Geometry types:")
print(geometry_types)


# =========================================================
# BOUNDING BOX
# =========================================================

geometries = []

for feature in wards:

    geometry_data = feature.get(
        "geometry"
    )

    if geometry_data:

        geometries.append(
            shape(geometry_data)
        )


combined = unary_union(
    geometries
)

print()
print("Combined boundary:")
print(
    combined.bounds
)


# =========================================================
# POINT CHECK
# =========================================================

print()
print("Point inside combined boundary:")
print(
    combined.covers(point)
)


# =========================================================
# FIND WARD
# =========================================================

print()
print("Finding ward...")

result = get_ward_for_location(
    LATITUDE,
    LONGITUDE
)


if result is None:

    print()
    print(
        "WARD NOT FOUND"
    )

else:

    print()
    print(
        "WARD FOUND"
    )

    print(
        result["ward"]
    )


print()
print("==============================")
print("DIAGNOSTIC COMPLETED")
print("==============================")