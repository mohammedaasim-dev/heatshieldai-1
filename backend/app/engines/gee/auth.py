import ee

def initialize_gee():
    """
    Initializes the Google Earth Engine API.
    """
    ee.Initialize(project='heatshieldai')
    print("GEE connected successfully")