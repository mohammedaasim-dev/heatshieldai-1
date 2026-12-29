import requests

from fastapi import APIRouter, HTTPException


router = APIRouter()


@router.get("/location")
def get_location(
    lat: float,
    lon: float
):
    # Validate coordinates

    if lat < -90 or lat > 90:
        raise HTTPException(
            status_code=400,
            detail="Invalid latitude."
        )

    if lon < -180 or lon > 180:
        raise HTTPException(
            status_code=400,
            detail="Invalid longitude."
        )

    url = (
        "https://nominatim.openstreetmap.org/reverse"
    )

    params = {
        "lat": lat,
        "lon": lon,
        "format": "geocodejson",
        "addressdetails": 1,
        "zoom": 10
    }

    headers = {
        "User-Agent":
            "HeatShieldAI/1.0"
    }

    try:

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        geocoding = (
            data.get("features", [{}])[0]
            .get("properties", {})
            .get("geocoding", {})
        )

        city = (
            geocoding.get("city")
            or geocoding.get("town")
            or geocoding.get("village")
            or geocoding.get("municipality")
        )

        # Fallback when Nominatim does not provide a city field
        if not city:
            label = geocoding.get("label", "")

            parts = [
                part.strip()
                for part in label.split(",")
                if part.strip()
            ]

            if len(parts) >= 2:
                city = parts[1]
            elif parts:
                city = parts[0]

        state = geocoding.get("state")

        country = geocoding.get("country")

        label = geocoding.get("label")

        return {
            "latitude": lat,
            "longitude": lon,
            "city": city,
            "state": state,
            "country": country,
            "display_name": label
        }

    except requests.RequestException as exc:

        print(
            "Reverse geocoding error:",
            exc
        )

        raise HTTPException(
            status_code=502,
            detail="Unable to determine location."
        )