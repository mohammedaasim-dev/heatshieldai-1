import ee

from app.engines.gee.population import (
    get_population_features,
)

ee.Initialize(
    project="heatshieldai"
)

locations = {
    "Hyderabad": (17.3850, 78.4867),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Anantapur": (14.6819, 77.6006),
}

for name, (lat, lon) in locations.items():

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    point = ee.Geometry.Point([lon, lat])

    try:
        result = get_population_features(point, 2020)

        print("Population:", result["population"])
        print("Population density:", result["population_density"])
        print("Year:", result["population_year"])
        print("Source:", result["population_source"])

    except Exception as e:
        print("ERROR:", e)