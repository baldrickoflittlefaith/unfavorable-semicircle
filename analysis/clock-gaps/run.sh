#!/bin/sh
# PY=python-with-numpy-scipy-Pillow sh analysis/clock-gaps/run.sh EMPTYFOLDER [step...]    from the project folder; needs gcc. About 3 minutes
export ST_TMP="$1" OMP_NUM_THREADS=1; shift; mkdir -p "$ST_TMP"
for s in ${@:-clocktest control main why why2}; do nice "${PY:-python3}" -B analysis/clock-gaps/$s.py > analysis/clock-gaps/$s.txt || exit 1; done
