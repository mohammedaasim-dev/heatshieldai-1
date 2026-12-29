import requests
import sys


BASE_URL = "http://127.0.0.1:8000"


LOCATIONS = {
    "Hyderabad": {
        "lat": 17.3850,
        "lon": 78.4867,
    },
    "Bengaluru": {
        "lat": 12.9716,
        "lon": 77.5946,
    },
    "Chennai": {
        "lat": 13.0827,
        "lon": 80.2707,
    },
    "Anantapur": {
        "lat": 14.6819,
        "lon": 77.6006,
    },
}


def test_endpoint(name, url):
    try:
        response = requests.get(
            url,
            timeout=120
        )

        print(f"{name}: HTTP {response.status_code}")

        if response.status_code != 200:
            print("  ERROR:", response.text[:500])
            return False

        return True

    except Exception as exc:
        print(f"{name}: FAILED")
        print("  ERROR:", exc)
        return False


def test_location(city, lat, lon):
    print("\n" + "=" * 70)
    print(city.upper())
    print("=" * 70)

    results = {}

    # --------------------------------------------------
    # LOCATION
    # --------------------------------------------------

    url = (
        f"{BASE_URL}/location"
        f"?lat={lat}&lon={lon}"
    )

    results["location"] = test_endpoint(
        "Location",
        url
    )

    # --------------------------------------------------
    # ENVIRONMENT
    # --------------------------------------------------

    url = (
        f"{BASE_URL}/environment"
        f"?lat={lat}&lon={lon}"
    )

    results["environment"] = test_endpoint(
        "Environment",
        url
    )

    # --------------------------------------------------
    # FORECAST
    # --------------------------------------------------

    url = (
        f"{BASE_URL}/forecast"
        f"?lat={lat}&lon={lon}&days=5"
    )

    results["forecast"] = test_endpoint(
        "Forecast",
        url
    )

    # --------------------------------------------------
    # WARD
    # --------------------------------------------------

    url = (
        f"{BASE_URL}/ward"
        f"?lat={lat}&lon={lon}"
    )

    try:
        response = requests.get(
            url,
            timeout=120
        )

        # Bengaluru should have a ward.
        # Other locations are allowed to return 404.
        if city == "Bengaluru":

            if response.status_code == 200:
                print("Ward: HTTP 200")
                results["ward"] = True
            else:
                print(
                    "Ward: FAILED — expected HTTP 200, "
                    f"got {response.status_code}"
                )
                print(response.text[:500])
                results["ward"] = False

        else:

            if response.status_code in [200, 404]:
                print(
                    f"Ward: HTTP {response.status_code} "
                    "(expected)"
                )
                results["ward"] = True
            else:
                print(
                    "Ward: FAILED — unexpected HTTP "
                    f"{response.status_code}"
                )
                print(response.text[:500])
                results["ward"] = False

    except Exception as exc:
        print("Ward: FAILED")
        print("  ERROR:", exc)
        results["ward"] = False

    # --------------------------------------------------
    # CITY RESULT
    # --------------------------------------------------

    passed = all(results.values())

    print("\nResult:", "PASS ✅" if passed else "FAIL ❌")

    return passed


def main():

    print("=" * 70)
    print("HEATSHIELD AI — BACKEND INTEGRATION TEST")
    print("=" * 70)

    print("\nBackend:", BASE_URL)

    # Check backend root first.
    try:
        response = requests.get(
            BASE_URL,
            timeout=10
        )

        if response.status_code != 200:
            print(
                "\nBackend root failed:",
                response.status_code
            )
            sys.exit(1)

        print("Backend root: HTTP 200 ✅")

    except Exception as exc:
        print("\nCannot connect to FastAPI:")
        print(exc)
        sys.exit(1)

    overall_pass = True

    for city, coords in LOCATIONS.items():

        passed = test_location(
            city,
            coords["lat"],
            coords["lon"]
        )

        if not passed:
            overall_pass = False

    print("\n" + "=" * 70)
    print("FINAL RESULT")
    print("=" * 70)

    if overall_pass:
        print("ALL BACKEND INTEGRATION TESTS PASSED ✅")
        sys.exit(0)
    else:
        print("SOME BACKEND TESTS FAILED ❌")
        sys.exit(1)


if __name__ == "__main__":
    main()