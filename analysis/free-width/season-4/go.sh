#!/bin/bash
R=$PWD
# go.sh timing | FOLDS : two processes side by side; begun again, it goes on where it stopped (claims of unfinished runs are dropped)
D=$R/analysis/free-width/season-4; cd $R
export S2_TMP=$D/s2 PYTHONPATH=analysis/straighten4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; rm -rf $D/claims; mkdir -p $D/claims
for a in 0 1; do (nice -n 5 python3 -B $D/run4w.py $1 $a >> $D/run-$a.log 2>&1; echo "exit $? $1 $(date +%H:%M)" >> $D/run-$a.log) & done; wait
