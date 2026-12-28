#!/bin/sh
# From the project folder: PY=python3 sh analysis/brother-level/run.sh   (numpy, scipy, Pillow; joins.py takes about a quarter of an hour, the rest three minutes)
export OMP_NUM_THREADS=1
for s in sides cuts finds rhythm blocks rhythm2 blocks2 joins joins2 figures; do nice ${PY:-python3} -B analysis/brother-level/$s.py > /dev/null || exit 1; done
