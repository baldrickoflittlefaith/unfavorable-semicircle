#!/bin/sh
# From the project folder: sh analysis/brother-band/run.sh WORK    (WORK = any scratch folder; PY = a Python with numpy, scipy and Pillow)
export OMP_NUM_THREADS=1; D=analysis/brother-band; I=analysis/brother-texture/brother-exact.png; W=${1:?scratch folder}; PY=${PY:-python3}
nice $PY -B $D/lines.py $I $W/bb.npz && nice $PY -B $D/lines2.py $I $W/bb.npz && nice $PY -B $D/figures.py $I $W/bb2.npz
for s in steps filter second_copy fill seam shades; do nice $PY -B $D/$s.py $I; done
