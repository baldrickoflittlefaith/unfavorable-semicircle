#!/bin/sh
# sh analysis/undither/run_trust.sh PY WORK : trust and randomness of every panel (needs the results of run_choose.sh and run_rest.sh), at most 3 processes
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; D=analysis/undither; P="nice -n 15 $1 -B $D/made.py $2"
until [ -s "$2/strip-odd-rows.npz" ]; do sleep 5; done
($P "bottom left" "bottom right" "bottom right, bright dots" "top right" > $D/trust-1.txt 2> "$2/trust1.err") &
($P "top left" "HARVEST top right" > $D/trust-2.txt 2> "$2/trust2.err") &
until [ -s "$2/strip-even-rows.npz" ]; do sleep 5; done
$P "strip, even rows" "strip, odd rows" "HARVEST top left, first" "HARVEST top left, second" "JALVINSACH, rows moved back" "HARVEST bottom" > $D/trust-3.txt 2> "$2/trust3.err"; wait
