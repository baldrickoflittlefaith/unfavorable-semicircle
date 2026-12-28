#!/bin/sh
# Repeats everything, from the project folder: sh analysis/dual-raw/run.sh [OUTDIR]    (a few minutes, one core). Needs numpy, scipy, Pillow, matplotlib; PY can name another Python.
PY=${PY:-python3}; D=analysis/dual-raw; O=${1:-$D}; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ulimit -v 6000000; mkdir -p "$O"
go() { o=$1; shift; echo "$o"; nice -n 15 "$PY" -B "$@" > "$O/$o.txt" 2>&1 || echo "FAILED $o"; }
go walls $D/walls.py; go layered $D/layered.py; go count $D/count.py "$O"; go colour $D/colour.py "$O/inks-raw.png"; go depths $D/depths.py "$O"; go order $D/order.py
go pieces-old $D/pieces.py old "$O"; go pieces-raw $D/pieces.py raw "$O"; go pictures $D/pictures.py "$O"
