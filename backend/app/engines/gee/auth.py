import gee

def initialize_gee():
    """
    Initializes the Google Earth Engine API.
    """
    gee.Initialize(project='heatshieldai')
    print("GEE connected successfully")