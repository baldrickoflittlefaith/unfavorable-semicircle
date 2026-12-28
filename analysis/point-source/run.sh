#!/bin/sh
# sh analysis/point-source/run.sh WORK OLD START PYTHON   from the project folder. Put together afterwards; the steps were run one by one, and this file has not been run from start to end. WORK: empty folder. OLD: folder with Blender 2.79b in snap/. START: pointgrid.npz left by analysis/blender-steps/point_grid.py.
set -e; D=analysis/point-source; W=$1; O=$2; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; P=$4; py() { f=$1; shift; nice "$P" -B $D/$f.py "$@"; }; old() { sh $D/old.sh "$O" "$W" "$1" 2>&1 | grep RESULT; }
py faces "$W" > $D/faces.txt; py grid "$W" "$3" > $D/grid.txt; py looks "$W" > $D/looks.txt; py parents "$W" "$3" > $D/parents.txt; py surface "$W" > $D/surface.txt; py state "$W" > $D/state.txt
old control.py; old masks.py; py direct "$W" > $D/direct.txt; py known "$W" > $D/known.txt; py unsmooth "$W" > $D/unsmooth.txt; py planes "$W" > $D/planes.txt; py moved "$W" > $D/moved.txt
old made.py; py compare "$W" made.npz > $D/compare-1.txt; old seeds.py; py near "$W" > $D/near.txt; for f in shapes seeds-0 seeds-1 seeds-2 seeds-3; do echo "== $f"; py compare "$W" $f.npz; done > $D/compare-2.txt
py describe "$W" > $D/describe.txt; py figure "$W"
