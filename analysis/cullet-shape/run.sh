#!/bin/sh
# Repeats everything, from the project folder: sh analysis/cullet-shape/run.sh READ.txt WORKDIR   (about 5 minutes)
# READ.txt: cullet_C.txt, made by analysis/sound-files/cullet_read.py in its work folder
D=analysis/cullet-shape; PY=${PY:-python3}; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p "$2"
nice "$PY" -B $D/order.py "$1" > $D/order.txt; nice "$PY" -B $D/rings.py "$1" > $D/rings.txt; nice "$PY" -B $D/mesh.py "$1" "$2" > $D/mesh.txt
for x in smooth noise shapes calm end; do nice "$PY" -B $D/$x.py "$2" > $D/$x.txt || echo "FAILED $x"; done
nice "$PY" -B $D/others.py > $D/others.txt; nice "$PY" -B $D/draw.py "$2"
