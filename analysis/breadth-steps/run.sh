#!/bin/sh
# sh analysis/breadth-steps/run.sh TOP OLD PYTHON   put together afterwards; the steps were run one by one. TOP holds bp (work folder of breadth-model) and bs (empty; copy looks/*.py into it, and Blender's noise.c into bs/src). OLD: folder with Blender 2.79b in snap/.
set -e; D=analysis/breadth-steps; B="$1/bp"; W="$1/bs"; export OMP_NUM_THREADS=1; old() { sh $D/old.sh "$O" "$W" "$1" 2>&1 | grep RESULT; }; O=$2
old list.py; nice "$3" -B $D/path.py "$B" "$W" > $D/path.txt; nice "$3" -B $D/corners.py "$B" "$W" > $D/corners.txt
old old_cube.py; nice "$3" -B $D/path2.py "$B" "$W" > $D/path2.txt; nice "$3" -B "$W/u.py" "$1"
nice "$3" -B $D/present.py "$B" "$W" > $D/present.txt; cc -O3 -o "$W/select" $D/select.c; "$W/select" "$W/keep.txt"
for f in second third fourth fifth; do nice "$3" -B "$W/$f.py" "$1"; done; nice "$3" -B $D/boxes.py "$W" > $D/boxes.txt
old solidify.py; old clamp.py; for f in fine joint; do nice "$3" -B $D/$f.py "$B" "$W" > $D/$f.txt; done
old real_chain.py > $D/real_chain.txt; nice "$3" -B $D/compare.py "$B" "$W" > $D/compare.txt; "$3" -B $D/figure.py "$B" "$W"
