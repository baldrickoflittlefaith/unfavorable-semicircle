#!/bin/sh
# Step 2 of CHECKS.txt, one list after another. Run from the project's folder: sh analysis/locus-closed/gate.sh WORK PYTHON      WORK/locus-mean.npy and missing.npz come from "lists.py WORK locus"
D=analysis/locus-closed; W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
for x in P3 N1 P1 P2; do
  [ -s $W/$x.npz ] || $P $D/lists.py $W $x >> $W/video.txt 2>&1
  $P $D/closed.py $W $x P 0 9 all; $P $D/closed.py $W $x P 0 9 hidden; $P $D/closed.py $W $x A 0 2; $P $D/closed.py $W $x B 0 2; $P $D/score.py $W $x > $W/score-$x.txt 2>&1
done > $W/gate-runs.txt 2>&1
