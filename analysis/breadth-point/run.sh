#!/bin/sh
# sh analysis/breadth-point/run.sh WORK OLD NEW_PYTHON PYTHON   put together afterwards; the steps were run one by one. WORK: empty folder. OLD: folder with Blender 2.79b unpacked in snap/. NEW_PYTHON has bpy==4.2.23. PYTHON has numpy, Pillow, matplotlib.
set -e; D=analysis/breadth-point; H=$(pwd); export OMP_NUM_THREADS=1; mkdir -p "$1/bl"
nice "$4" -B $D/places.py "$1" > $D/places.txt; nice "$4" -B $D/list.py > $D/list.txt
nice "$4" -B $D/bands.py "$1" > $D/bands.txt; nice "$4" -B $D/spin.py "$1" > $D/spin.txt
sh $D/old.sh "$2" "$1/bl" screw.py 2>&1 | grep RESULT > $D/screw.txt; (cd "$1/bl" && nice "$3" -B "$H/$D/screw.py" 2>&1 | grep RESULT) >> $D/screw.txt
nice "$4" -B $D/mixed.py "$1" > $D/mixed.txt; nice "$4" -B $D/mixed_made.py > $D/mixed_made.txt
sh $D/old.sh "$2" "$1/bl" primitives.py 2>&1 | grep RESULT > $D/primitives.txt
nice "$4" -B $D/point.py "$1" > $D/point.txt      # needs 3.5 GB
nice "$4" -B $D/known.py > $D/known.txt; nice "$4" -B $D/edges.py "$1" > $D/edges.txt; nice "$4" -B $D/figure.py "$1"
