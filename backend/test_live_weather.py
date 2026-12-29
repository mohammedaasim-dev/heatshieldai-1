from app.engines.weather.live_weather import get_live_weather


LATITUDE = 12.97194
LONGITUDE = 77.59369


print()
print("==============================")
print("HEATSHIELD AI - LIVE WEATHER")
print("==============================")


weather = get_live_weather(
    LATITUDE,
    LONGITUDE
)


for key, value in weather.items():

    print(
        f"{key}: {value}"
    )


print("==============================")