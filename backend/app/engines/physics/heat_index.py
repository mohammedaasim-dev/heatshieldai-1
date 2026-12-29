def celsius_to_fahrenheit(temperature_celsius):
    """
    Convert Celsius to Fahrenheit.
    """
    return (temperature_celsius * 9 / 5) + 32


def fahrenheit_to_celsius(temperature_fahrenheit):
    """
    Convert Fahrenheit to Celsius.
    """
    return (temperature_fahrenheit - 32) * 5 / 9


def calculate_heat_index(
    temperature_celsius,
    relative_humidity
):
    temperature_f = celsius_to_fahrenheit(
        temperature_celsius
    )

    heat_index = (
        -42.379
        + (2.04901523 * temperature_f)
        + (10.14333127 * relative_humidity)
        - (0.22475541 * temperature_f * relative_humidity)
        - (0.00683783 * (temperature_f ** 2))
        - (0.05481717 * (relative_humidity ** 2))
        + (0.00122874 * (temperature_f ** 2) * relative_humidity)
        + (0.00085282 * temperature_f * (relative_humidity ** 2))
        - (0.00000199 * (temperature_f ** 2) * (relative_humidity ** 2))
    )

    heat_index_celsius = fahrenheit_to_celsius(
        heat_index
    )

    return round(heat_index_celsius, 2)


if __name__ == "__main__":
    print(calculate_heat_index(22.78, 77.04))