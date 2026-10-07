#!/ascldap/users/smturbe/.conda/envs/metpy/bin/python
"""
simple_timeseries.py

This is an example of a simple python script to generate a single
timeseries with example data. 

Run this file via 
    ./simple_timeseries.py
"""
import xarray as xr
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from util import fix_longitudes


# Paths and such
SCREAM_DATA_DIR="/gpfs/bhillma/scream-decadal/decadal-production-run6-20240708.ne1024pg2_ne1024pg2.F20TR-SCREAMv1.pnetcdf/run"
CASE_NAME = f"output.scream.decadal.monthlyAVG_ne30pg2"
INPUT_FILES=f"{SCREAM_DATA_DIR}/{CASE_NAME}/{CASE_NAME}.AVERAGE.nmonths_x1.2000-*.nc"

# Load multiple files into one dataset
ds = xr.open_mfdataset(INPUT_FILES, concat_dim="t")
ds = ds.assign_coords(time=("time", pd.to_datetime([str(t) for t in ds.time.values])))
iwp_mean = ds["IceWaterPath"].mean(dim=["ncol"])
lwp_mean = ds["LiqWaterPath"].mean(dim=["ncol"])
print(iwp_mean)  # has dimension of time only

# Plot two variables on the same figure
fig, ax = plt.subplots(1,2, figsize=(15,5))
# using xarray's plot (wraps matplotlib.plot)
iwp_mean.plot(ax=ax[0], label="IWP")
lwp_mean.plot(ax=ax[0], label="LWP")
ax[0].legend()
# using matplotlib directly
mo_array = np.arange(len(iwp_mean.time))+1
ax[1].plot(mo_array, iwp_mean, label="IWP")
ax[1].plot(mo_array, lwp_mean, label="LWP")
ax[1].set(ylabel="WaterPath (kg/m$^2$)", xlabel="Month")
ax[1].set(xticks=np.linspace(1,12,12))
ax[1].legend()
plt.savefig("plots/simple_timeseries.png")
print("saved as plots/simple_timeseries.png")
plt.close()


