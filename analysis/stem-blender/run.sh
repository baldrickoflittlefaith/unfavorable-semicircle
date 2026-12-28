#!/bin/sh
# sh analysis/stem-blender/run.sh WORK BLENDER_PYTHON PYTHON   put together afterwards; the steps were run one by one. BLENDER_PYTHON has bpy==4.2.23, PYTHON has numpy, scipy, matplotlib
set -e; D=analysis/stem-blender; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2; ulimit -v 4000000
nice "$2" -B $D/order42.py "$1"
for s in square pooled carry shortfall rim; do nice "$3" -B $D/$s.py "$1" > $D/$s.txt; done
sh $D/extrude.sh "$1" "$2" 100
nice "$2" -B $D/remesh.py "$1" > $D/remesh.txt
for s in halves corners; do nice "$3" -B $D/$s.py "$1" > $D/$s.txt; done
nice "$3" -B $D/figure.py "$1"
