#!/bin/sh
# Repeats everything, from the project folder: sh analysis/blender-real/run.sh WORKDIR   (about an hour, 3 GB in WORKDIR, delete it afterwards)
# WORKDIR/env must hold real Blender:  python3.11 -m venv WORKDIR/env && WORKDIR/env/bin/pip install --no-cache-dir --only-binary :all: bpy==4.2.23
W=$1; D=analysis/blender-real; PY=${PY:-python3}; mkdir -p "$W/user" "$W/tmp" $D/results; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 BLENDER_USER_RESOURCES="$W/user" TMPDIR="$W/tmp"
nice -n 15 "$PY" -B $D/meshes.py "$W" > $D/results/meshes.txt
for j in "0 main" "1 main" "2 main" "0 locus" "1 locus" "2 locus" "3 locus"; do taskset -c 2 nice -n 15 "$W/env/bin/python" -B $D/blend.py "$W" $j > "$W/log_$(echo $j | tr ' ' _).txt" 2>&1 || echo "FAILED $j"; done
grep -hE '^shape' "$W"/log_*.txt | cut -d'{' -f1 | sort -u > $D/results/blender-log.txt
for x in same:same score_real:score locus_like:locus-like cells:cells middle:middle; do nice -n 15 "$PY" -B $D/${x%:*}.py "$W" > $D/results/${x#*:}.txt 2>&1 || echo "FAILED $x"; done
nice -n 15 "$PY" -B $D/figure.py "$W"
