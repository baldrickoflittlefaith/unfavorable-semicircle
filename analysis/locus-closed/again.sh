#!/bin/sh
# The second attempt of CHECKS.txt: made lists first, then LOCUS. Run from the project's folder: sh analysis/locus-closed/again.sh WORK PYTHON
D=analysis/locus-closed; W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
one() { $P $D/again.py $W $1 P 0 2 all; $P $D/again.py $W $1 P 0 2 hidden; $P $D/again.py $W $1 A 0 0 all; $P $D/again.py $W $1 B 0 0 all; }
{ for x in N1 P3 P1 P2; do one $x; done; $P $D/again.py $W score P1 P2 P3 N1 > $W/score-again.txt
  $P $D/again.py $W locus P 0 0 hidden; rm -f $W/runs/locus-P-shuffled-0.npz; T0=19.2 $P $D/again.py $W locus P 0 0 shuffled; $P $D/again.py $W locus P 0 0 shuffled64; one locus; $P $D/again.py $W score locus > $W/score-again-locus.txt; } > $W/again-runs.txt 2>&1
