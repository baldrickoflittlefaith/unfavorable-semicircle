#!/bin/sh
# All steps, from the project folder:   PY=python3 sh analysis/brill-genuine/run.sh   (numpy, scipy, Pillow, matplotlib; about two minutes)
export OMP_NUM_THREADS=1; cd "$(dirname "$0")/../.." || exit; D=analysis/brill-genuine
for s in public rhythm rows2 greys lead_check tiles straight_down; do nice $PY -B $D/$s.py > $D/$s.txt; done; nice $PY -B $D/figure.py
