#!/usr/bin/env python
"""This is a utility script to hold your custom and oft used functions."""
import xarray as xr 
import numpy as np


def fix_longitudes(lon):
    """Makes sure the longitude goes from -180 to 180, not 0 to 360"""
    return ((lon + 180) % 360) - 180