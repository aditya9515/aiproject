import geopandas as gpd

def load_india_map(path):
    return gpd.read_file(path)