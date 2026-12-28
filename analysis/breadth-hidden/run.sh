#!/bin/sh
# sh analysis/breadth-hidden/run.sh WORK PYTHON   from the project folder. WORK holds align.npz and rule.npz of breadth-mixed. Written afterwards; the steps were run one by one.
set -e; D=analysis/breadth-hidden; python3 -B $D/sheet.py > $D/sheet.txt; for f in hues width scale scale2 decode nature edges compare; do nice "$2" -B $D/$f.py "$1" > $D/$f.txt; done; nice "$2" -B $D/figure.py "$1"
