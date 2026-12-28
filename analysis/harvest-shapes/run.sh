#!/bin/bash
# From the project folder: bash analysis/harvest-shapes/run.sh WORK PYTHON     WORK: the folder that analysis/harvest-bytes/run.sh filled. About 6 minutes. Written afterwards from the steps as they were run.
W=$(realpath "$1"); PY=$2; D="$PWD/analysis/harvest-shapes"; V=$(ls "$PWD"/one-offs/second-channel/*HARVEST-*.webm); export OMP_NUM_THREADS=1 PYTHONPATH="$PWD/analysis/harvest-bytes:$D"; cd "$W"
for s in shapes_vox shapes_low low_byte slide; do nice "$PY" -B "$D/$s.py" > "$D/$s.txt"; done; nice "$PY" -B "$D/figure.py" "$D"; nice "$PY" -B "$D/harvest_vox.py" "$V" > "$D/harvest_vox.txt"; rm -f shapes-*.pgm
