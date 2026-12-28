#!/bin/sh
# Later additions of CHECKS.txt: N2 and the shuffled runs of 64, first and second attempt. Run from the project's folder: sh analysis/locus-closed/later.sh WORK PYTHON
D=analysis/locus-closed; W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
T0=19.2 $P $D/again.py $W locus P 0 0 shuffled64
for x in N2; do                                          # T3 and T1 were not made, for want of time (CHECKS.txt)
  [ -s $W/$x.npz ] || $P $D/lists.py $W $x >> $W/video.txt 2>&1
  $P $D/closed.py $W $x P 0 2 all; $P $D/closed.py $W $x P 0 2 hidden; $P $D/closed.py $W $x A 0 0; $P $D/closed.py $W $x B 0 0; $P $D/score.py $W $x > $W/score-$x.txt 2>&1
  $P $D/again.py $W $x P 0 2 all; $P $D/again.py $W $x P 0 2 hidden; $P $D/again.py $W $x A 0 0 all; $P $D/again.py $W $x B 0 0 all; $P $D/again.py $W score $x > $W/score-again-$x.txt 2>&1
done
$P $D/dragged.py $W                                       # D3 and D1
for x in D3 D1; do
  $P $D/closed.py $W $x P 0 2 all; $P $D/closed.py $W $x P 0 2 hidden; $P $D/score.py $W $x > $W/score-$x.txt
  $P $D/again.py $W $x P 0 2 all; $P $D/again.py $W $x P 0 2 hidden; $P $D/again.py $W $x A 0 0 all; $P $D/again.py $W $x B 0 0 all; $P $D/again.py $W score $x > $W/score-again-$x.txt
done
