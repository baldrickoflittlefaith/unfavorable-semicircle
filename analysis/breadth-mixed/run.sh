#!/bin/sh
# sh analysis/breadth-mixed/run.sh WORK OLD PYTHON   from the project folder. WORK: empty folder. OLD: folder with Blender 2.79b in snap/ (only for hue_blend.py). Written afterwards; the steps were run one by one.
set -e; D=analysis/breadth-mixed; for f in align rule lag; do nice "$3" -B $D/$f.py "$1" > $D/$f.txt; done
nice "$3" -B $D/figure.py "$1"; sh $D/old.sh "$2" "$1" hue_blend.py 2>&1 | grep RESULT > $D/hue_blend.txt
