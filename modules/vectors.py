import geopandas as gpd
from settings import UTM
from config import LOC_DISTR, LOC_ROADS


def _process_vector(file, need_name=False):
    gdf = gpd.read_file(file).to_crs(UTM)
    gdf['geometry'] = gdf['geometry'].make_valid()
    gdf = gdf[~gdf.geometry.is_empty].copy()

    if need_name:
        if not 'name' in gdf.columns:
            gdf = gdf.reset_index().rename(columns={"index": "name"})
        elif gdf['name'].isna().any():
            gdf['name'] = gdf['name'].fillna(
                gdf.index.to_series().astype(str)
            )

        return gdf[['geometry', 'name']]
    else:
        return gdf[['geometry']]


def ensure_spatial_overlap(districts_gdf, ee_image):
    """
    Checks whether the district vectors belong the raster imagery from GEE assets
    """

    from shapely.geometry import box
    
    target_crs = 'EPSG:4326'
    
    image_coords = ee_image.geometry().bounds().coordinates().getInfo()[0]
    x = [c[0] for c in image_coords]
    y = [c[1] for c in image_coords]
    image_box = (min(x), min(y), max(x), max(y))

    distr_prev_coords = gpd.GeoSeries([box(*districts_gdf.total_bounds)], crs='EPSG:32637')
    distr_new_coords = distr_prev_coords.to_crs(target_crs)
    
    return box(*distr_new_coords.total_bounds).intersects(box(*image_box))


def load_vectors():
    missing = [p for p in (LOC_DISTR, LOC_ROADS) if not p.is_file()]

    if missing:
        for p in missing:
            print(f'File {p} not found')

        return {}
    else:
        return {
            'districts_gdf': _process_vector(LOC_DISTR, need_name=True),
            'roads': _process_vector(LOC_ROADS)
        }