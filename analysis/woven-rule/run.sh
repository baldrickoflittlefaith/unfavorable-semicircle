#!/bin/sh
# From the project folder: sh analysis/woven-rule/run.sh PY     (PY = a Python with numpy, scipy, Pillow and scikit-learn). About 5 minutes.
PY=$1; W=analysis/woven-rule; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=2
for t in t0 t1 t7 t9 t10; do nice $PY -B $W/$t.py > $W/$t.txt; done
for t in shares smooth trees made; do nice $PY -B $W/t2.py $t > $W/$t.txt; done
nice $PY -B $W/figure.py
