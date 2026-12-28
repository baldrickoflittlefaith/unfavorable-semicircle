#!/bin/sh
# Repeats everything, from the project folder: sh analysis/blender-remesh/run.sh   Needs scipy; PY can name another Python. Runs no Blender.
PY=${PY:-python3}; D=analysis/blender-remesh; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ulimit -v 8000000; mkdir -p $D/results
for x in score deeper inner repeats; do nice -n 15 "$PY" -B $D/$x.py > $D/results/$x.txt 2>&1 || echo "FAILED $x"; done
nice -n 15 "$PY" -B $D/last.py 2>&1 | sed -n '/THIRD/,$p' > $D/results/last.txt
nice -n 15 "$PY" -B $D/figure.py
# results/score-first.txt is the run of the plan as written, before the tail finder was mended and H and depth 7 were added
