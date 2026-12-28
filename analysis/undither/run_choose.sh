#!/bin/sh
# sh analysis/undither/run_choose.sh PY WORK : all panels, two at a time
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p "$2"
one() { nice -n 15 "$1" -B analysis/undither/choose.py "$2" "$3" > "analysis/undither/scores-$4.txt" 2> "$3/$4.err"; }
(one "$1" "bottom left" "$2" bottom-left; one "$1" "top left" "$2" top-left; one "$1" "strip, even rows" "$2" strip-even-rows) &
(one "$1" "bottom right" "$2" bottom-right; one "$1" "top right" "$2" top-right) &
(one "$1" "strip, odd rows" "$2" strip-odd-rows; one "$1" "bottom right, bright dots" "$2" bottom-right-bright-dots) &
wait
