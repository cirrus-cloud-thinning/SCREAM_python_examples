# SCREAM Analysis Python Tutorial

This is designed to be a useful intro to python analysis using SCREAM model output as example data. Note, this tutorial was created on flight, so will need some adjustments of paths and such to work for you on a new workspace.

Examples included in this tutorial:
- ```hello.py``` the classic first coding example. Prints "Hello world!" **Start here if first time using python**
- ```simple_timeseries.py``` A simple script for plotting a timeseries of example data from the decadal SCREAM simulation.
- ```simple_global_map.py``` Provides a template for plotting data (time-averaged) on a global map or a regional subset using output from the decadal simulation of SCREAM.
- ```joint_histogram.py``` Provides an example using np.histogram2d() and plotting it.

TODO: 
- [ ] ```zonal_mean_seasonal.py`` Provides a template for generating zonal means and seasonal averages using multiple datasets as input that span an entire year or multiple years.
- [ ] ```conditionally_sampled_histograms.py``` Provides a template for generating histograms that are conditionally sampled (composite analysis).

## Setting up your conda environment

This is a list of packages that you need for this tutorial; however, you can add more as you learn. Best practice is to create a new virtual (conda) environment for each project.

```
conda create -n metpy -c conda-forge -c defaults python numpy scipy xarray metpy cartopy pandas matplotlib dask cftime netcdf4
conda activate metpy
```


## Running the example scripts

### 1. Run it on the command line using python

Make sure you have activated the right conda environment for analysis. See [Setting up your conda environment](#setting-up-your-conda-environment).
```
conda activate metpy
python example_script.py
```

### 2. Run it on the command line using ```./```
 
| WARNING: Adjust the shebang at the top of every python file before attempting this

Run it on the command line using ```./```. This only works if you added a shebang at the top of the document (something like 
```#!/usr/bin/env python```). And you have to make sure the file is executable.

```
chmod +x example_script.py
./example_script.py
```

### 3. Run it through conda

```
conda run -n metpy python example_script.py
```

### 4. Submit to the slurm batch

This is necessary for bigger jobs, larger datasets, or more data manipulations. This is also good practice to not run everything on the login nodes. See [submit_py_job.sh](submit_py_job.sh). Basically, you adjust the slurm sbatch settings at the top, change the python script to the one you want to run, then submit the batch job.

```
sbatch submit_py_job.sh
```

Alternatively you can start an interactive batch job on a single node to then run the python scripts from the command line.

```
salloc --nodes=1 --time=30:00 --account=<your_acct> --reservation=flight-cldera
ssh <node_allocated_for_interactive_job>
```

#### Other useful SLURM commands

```squeue``` shows the list of jobs waiting in the queue or running on your machine/HPC (this will show everyone)
```squeue -u your_user_name``` filters the jobs by your username
```scancel job_id``` made a mistake with your script? Delete the job before it finishes running


#### Why you should use the queue

So you don't get emails that look like this

![](plots/slurm_jobs_email_snippet.png)

## VS Code

[Here](https://code.visualstudio.com/docs/reference/default-keybindings) is a list of shortcuts for VScode. 


## Plotting help

[Colomaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html) names and options available
[named colors](https://matplotlib.org/stable/gallery/color/named_colors.html) give a list of all named colors, otherwise use RGB values
[E3SM grid help](https://e3sm.atlassian.net/wiki/spaces/DOC/pages/1210023949/Plotting+data+on+SE+native+grid) plotting the unstructured grid (native grid E3SM)
[strings](https://fstring.help/cheat/) cheatsheet for manipulating strings in python
[map projections](https://scitools.org.uk/cartopy/docs/v0.15/crs/projections.html) different ways to map the globe (Most common is PlateCarree; old global map was Mercator, new is similar to Robinson)


## Contact me
 
Sami Turbeville (@smturbev, smturbeville@gmail.com)
