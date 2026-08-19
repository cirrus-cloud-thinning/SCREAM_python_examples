#!/ascldap/users/smturbe/.conda/envs/metpy/bin/python
"""
joint_histogram.py

Example using np.histogram(), plt.hist(), and scipy.stats.binned_statistic_2d()
"""
import xarray as xr 
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


# Paths and such
SCREAM_DATA_DIR="/gpfs/bhillma/scream-decadal/decadal-production-run6-20240708.ne1024pg2_ne1024pg2.F20TR-SCREAMv1.pnetcdf/run"
CASE_NAME = f"output.scream.decadal.monthlyAVG_ne30pg2"
INPUT_FILE=f"{SCREAM_DATA_DIR}/{CASE_NAME}/{CASE_NAME}.AVERAGE.nmonths_x1.2000-01-01-00000.nc"

def calc_albedo(ds, var_name_swup="SW_flux_up_at_model_top", var_name_swdn="SW_flux_dn_at_model_top"):
    """Returns albedo. Albedo = SW_up/SW_down"""
    return ds[var_name_swup]/ds[var_name_swdn]

def plot_jhist(ds, x_var_name, y_var_name, z_var_name=None, savename=None, **kwargs):
    """ Plots the joint histogram of var1 and var2 (np.histogram2d()). 
        If var3 is provided, plots a joint histogram with color values 
        corresponding to the mean of var3 (scipy.stats.binned_statistic_2d()).
    """
    # Clean up the data
    x = ds[x_var_name].values.flatten()
    y = ds[y_var_name].values.flatten()
    # Make sure no NaNs in the data
    x = x[~np.isnan(y)]
    y = y[~np.isnan(y)]
    y = y[~np.isnan(x)]
    x = x[~np.isnan(x)]

    # Calculate the joint histogram
    hist, x_edges, y_edges = np.histogram2d(x, y, **kwargs)
    
    # Calculate the midpoint of each bin
    x_mids = (x_edges[1:]+x_edges[:-1])/2
    y_mids = (y_edges[1:]+y_edges[:-1])/2
    
    # Plot the joint histogram
    fig, ax = plt.subplots(1,1, figsize=(6,5))
    im = ax.contourf(x_mids, y_mids, hist.T)
    plt.colorbar(im, ax=ax)
    if savename is not None:
        plt.savefig(savename)
        print(f"saved as {savename}")
        plt.close()
    return fig

if __name__=="__main__":
    var1="LW_flux_up_at_model_top"
    var2="albedo"
    ds = xr.open_dataset(INPUT_FILE)
    ds["albedo"] = calc_albedo(ds)
    # Plots the 2D histogram
    plot_jhist(ds, var1, var2, savename=f"plots/jhist_nphistogram_{var1}_{var2}.png", 
               bins=[np.linspace(80,310,15), np.linspace(0,1,10)])
    print("Done!")


