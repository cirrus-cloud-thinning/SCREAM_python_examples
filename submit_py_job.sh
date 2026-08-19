#!/bin/bash
#SBATCH --nodes=1
#SBATCH --job-name=py_plot
#SBATCH --time=00:40:00
#SBATCH --account=<your-acct>
#SBATCH --reservation=flight-cldera
#SBATCH --partition=short,batch
#SBATCH --qos=normal
#SBATCH --mail-user=smturbe@sandia.gov
#SBATCH --mail-type=END
#SBATCH --output=batch_logs/pyplt%j.o
#SBATCH --error=batch_logs/pyplt%j.e

set -evx

echo "start"
conda run -n metpy --no-capture-output python -u simple_timeseries.py
echo "done"
