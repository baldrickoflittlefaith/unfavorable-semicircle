#!/bin/sh
# sh analysis/undither/run_rest.sh PY WORK : HARVEST and JALVINSACH. Waits for a free place among at most 3 processes
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; D=analysis/undither; P="nice -n 15 $1 -B"
free() { while [ "$(pgrep -fc "^[^ ]*python[^ ]* -B $D/")" -ge 3 ]; do sleep 5; done; }
for n in "HARVEST top left, first" "HARVEST top left, second" "HARVEST top right" "HARVEST bottom" "JALVINSACH, rows moved back"; do free; f=$(echo "$n" | tr -d , | tr ' ' -); $P $D/choose.py "$n" "$2" > "$D/scores-$f.txt" 2> "$2/$f.err" & sleep 5; done; wait
