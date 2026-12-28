#!/bin/sh
# sh analysis/stem-ball/run.sh WORK BLENDER_PYTHON PYTHON   from the project folder; one process at a time. BLENDER_PYTHON has bpy==4.2.23, PYTHON has numpy and scipy (matplotlib for the figure)
set -e; D=analysis/stem-ball; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MALLOC_ARENA_MAX=2; ulimit -v 4000000
for s in nets short; do nice "$3" -B $D/$s.py "$1" > $D/$s.txt; done
nice "$2" -B $D/model.py "$1" > $D/model.txt
for s in test rim seven layers; do nice "$3" -B $D/$s.py "$1" > $D/$s.txt; done
: > $D/editor.txt; for i in 0 1 2 3 4 5 6 7; do nice "$2" -B $D/editor.py "$1" $i 2>/dev/null | grep "|\|modifier" >> $D/editor.txt; done
nice "$2" -B $D/counts.py "$1" > $D/counts.txt
nice "$3" -B $D/boxes.py "$1" > $D/boxes.txt
nice "$3" -B $D/figure.py "$1"
