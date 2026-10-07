#!/usr/bin/env python
"""This is a utility script to hold your custom and oft used functions."""
import xarray as xr 
import numpy as np


def fix_longitudes(lon):
    """Makes sure the longitude goes from -180 to 180, not 0 to 360"""
    return ((lon + 180) % 360) - 180

def get_latlon_box(ds, lat0, lat1, lon0, lon1, lats=None, lons=None):
    """Returns a subsection of the dataset within the lat-lon box"""
    if lats is None:
        # Get lats and lons
        lats = ds.lat.values
    if lons is None:
        lons = fix_longitudes(ds.lon.values)

    # Normalize bounds
    lat_min, lat_max = min(lat0, lat1), max(lat0, lat1)
    lon_min, lon_max = min(lon0, lon1), max(lon0, lon1)

    # Latitude mask
    lat_mask = (lats >= lat_min) & (lats <= lat_max)

    # Longitude mask with wrap handling
    if lon0 <= lon1:
        lon_mask = (lons >= lon0) & (lons <= lon1)
    else:
        # box crosses dateline in normalized coordinates
        lon_mask = (lons >= lon0) | (lons <= lon1)

    col_mask = lat_mask & lon_mask
    sel_idxs = np.where(col_mask)[0]

    return ds.isel({"ncol":sel_idxs})
