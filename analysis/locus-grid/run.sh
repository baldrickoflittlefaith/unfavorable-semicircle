#!/bin/sh
# Repeats everything, from the project folder:  sh analysis/locus-grid/run.sh        Printed results: results/NAME.txt. work/ can be deleted.
cd "$(dirname "$0")/../.." || exit 1
ulimit -v 6000000; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1; D=analysis/locus-grid; mkdir -p $D/results $D/work
go() { echo "$1"; nice -n 19 python3 -W ignore $D/$1.py > $D/results/${2:-$1}.txt 2>&1 || echo "FAILED $1"; }
go grid peaks; go mirror; go video_steps; go hold; go piece; go cells; go onecell; go fill; go order; go inside; go figure
