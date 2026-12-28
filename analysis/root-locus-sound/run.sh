#!/bin/bash
# Everything here from the start: bash analysis/root-locus-sound/run.sh PYTHON     PYTHON needs numpy and scipy. About an hour on two processors, no temporary files.
ulimit -v 6000000; export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=${1:?python}; H=$(cd "$(dirname "$0")" && pwd); P=$H/../..
R="$P/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐ROOT.webm"; L=$(ls "$P"/archive-org/unfavorablesemicircle_201912/youtube2/*LOCUS\ 12-*.webm)
nice $PY -I $H/wave.py "$R" "$L"; nice $PY -I $H/filter.py "$R" "$L"
two() { nice $PY -I $H/search.py "$1" 0 2 $2 & nice $PY -I $H/search.py "$1" 1 2 $2 & wait; }
two ROOT; two DELOCK; two LOCK; two "BRILL 49999"; two 574016 "4 6"; two UPRIGHT "10 1"; $PY -I $H/summary.py
