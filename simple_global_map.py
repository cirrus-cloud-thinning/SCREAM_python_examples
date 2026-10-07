#!/ascldap/users/smturbe/.conda/envs/metpy/bin/python
"""
simple_global_map.py

This is an example of a simple python script to generate a single
map with example data. In this example, we take the annual mean of the
given data. 

Run this file via 
    ./simple_global_map.py or 
    conda run -n smt_met python simple_global_map.py
    conda activate smt_met && python simple_global_map.py

For submitting to as a batch job via slurm, see submit_py_scripts.sh
"""

import xarray as xr 
import uxarray as ux
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from scipy.interpolate import griddata
from util import fix_longitudes


# Paths and such
SCREAM_DATA_DIR="/gpfs/bhillma/scream-decadal/decadal-production-run6-20240708.ne1024pg2_ne1024pg2.F20TR-SCREAMv1.pnetcdf/run"
CASE_NAME = f"output.scream.decadal.monthlyAVG_ne30pg2"
INPUT_FILE=f"{SCREAM_DATA_DIR}/{CASE_NAME}/{CASE_NAME}.AVERAGE.nmonths_x1.2000-01-01-00000.nc"

def plot_map(infile, var_name, method="tri", savename="plots/example_map.png"):
    """
    Saves a time-averaged global map figure for the given variable.
    """
    # Load dataset and prep for plotting
    ds = xr.open_dataset(infile)  # use xr.open_mfdatasets() for multiple files
    ds = ds[[var_name, "lat", "lon"]]
    # Take the time-mean (i.e., mean of the year 2000-01-01)
    ds = ds.mean(dim=["time"])
    # if you have a 3D variable (select the nearest level)
    ds = ds.sel(lev=200, method='nearest')
    # if you know which index that is
    ds = ds.isel(lev=0)
    # select a range
    ds = ds.isel(lat=slice(0,20))
    print(ds)  # Sanity check

    # Set up the figure
    fig = plt.figure(figsize=(10,6))
    proj= ccrs.PlateCarree()
    # Set up the subplot (matplotlib.Axes aka ax)
    ax = fig.add_subplot(1,1,1, projection=proj)
    ax.set_global()
    ax.coastlines()
    ax.add_feature(cfeature.STATES, edgecolor="black", linewidth=0.5)
    gl = ax.gridlines(draw_labels=True)  # Add gridlines for lat-lon
    gl.right_labels=False  # Adjust which labels are on/off
    # ax.set_extent([-125, -112, 32, 42])  # Set lat-lon box

    # Plot the data! 
    # You can choose between regridding to a regular lat-lon
    # or plotting on the native unstructured grid via triangulation
    lat = ds.lat.values
    lon = fix_longitudes(ds.lon.values)
    if method in ["tri", "triangulation"]:
        im = ax.tripcolor(lon, lat, ds[var_name], transform=proj)
    elif method=="regrid":
        nlon, nlat = 360, 180  # Regrid to a 1x1 deg grid
        lon_reg = np.linspace(-180, 180, int(nlon))
        lat_reg = np.linspace(-90, 90, int(nlat))
        data_regridded = griddata((lon, lat), ds[var_name], (lon_reg[None,:], lat_reg[:,None]), method="nearest")
        im = ax.pcolormesh(lon_reg, lat_reg, data_regridded, transform=proj)
    elif method=="scatter":
        # Plot actual grid points
        ax.scatter(lon, lat, c=ds[var_name])
    elif method=="native":
        # uxarray
        grid_file="/projects/cct/e3sm/grids/CAx32pg2_scrip.nc"
        uxds = ux.open_dataset(grid_file, INPUT_FILE, chunks=-1)
        uxds["random_data_face"].plot(
    cmap="viridis", title="UxDataArray Plot Accessor", aspect=1
)
    else:
        # user input invalid method
        raise ValueError(f"method {method} not known")
    
    # Add colobar
    if "units" in list(ds.attrs):
        var_units = ds.attrs["units"]
    else:
        var_units = ""
    plt.colorbar(im, ax=ax, label=var_name)
    plt.savefig(savename)
    plt.close()  # plt.show() to view figure in interactive mode or jupyter notebooks
    print(f"saved as {savename}")

if __name__=="__main__":
    plot_map(INPUT_FILE, "LongwaveCloudForcing")
