def calculate_uhii(
    urban_temperature,
    vegetation_temperature
):
    """
    Calculate Urban Heat Island Intensity (°C).
    """

    uhii = urban_temperature - vegetation_temperature

    return round(uhii, 2)

if __name__ == "__main__":

    urban = 38.4
    vegetation = 31.2

    print(
        calculate_uhii(
            urban,
            vegetation
        )
    )