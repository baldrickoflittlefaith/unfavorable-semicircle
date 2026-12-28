#!/bin/sh
# sh analysis/breadth-dither/run.sh WORK WORK2 PYTHON   from the project folder. WORK holds hues.npz and source.npz of analysis/breadth-hidden; WORK2 is an empty folder. Written afterwards; the steps were run one by one.
set -e; D=analysis/breadth-dither; r() { f=$1; shift; nice "$PY" -B $D/$f.py "$@"; }; PY=$3
for f in pattern flat phase sequence candidates invert strings channel sharpen lowred; do r $f > $D/$f.txt; done; for c in below rows; do r sequence $c | grep -E "CONTROL|F2"; done > $D/sequence-controls.txt
r amount "$1" > $D/amount.txt; r levels "$2" > $D/levels.txt; r passes > $D/passes.txt; cp "$1/hues.npz" "$1/source.npz" "$2/"; nice "$PY" -B analysis/breadth-hidden/compare.py "$2" > $D/compare.txt
