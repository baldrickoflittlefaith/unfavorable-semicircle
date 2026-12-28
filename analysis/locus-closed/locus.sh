#!/bin/sh
# Step 3 of CHECKS.txt, only after the gate has been passed. Run from the project's folder: sh analysis/locus-closed/locus.sh WORK PYTHON      starts that exist are not repeated; the order is that in which they were run on a busy machine
D=analysis/locus-closed; W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
while read x; do $P $D/closed.py $W locus $x; done > $W/locus-runs-2.txt 2>&1 <<X
P 0 1 all
P 0 0 hidden
A 0 0
B 0 0
P 0 0 shuffled
P 0 0 shuffled64
X
$P $D/score.py $W locus > $W/score-locus.txt 2>&1
