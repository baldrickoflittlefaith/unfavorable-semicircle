#!/bin/bash
R=$PWD
# go.sh : both halves of the runs side by side; begun again, it goes on where it stopped
D=$R/analysis/straighten4/five-fifths; cd $R
export S2_TMP=$D/s2 PYTHONPATH=analysis/straighten4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; [ -f $D/start ] || date +%s > $D/start
for a in 0 1; do (nice -n 5 python3 -B $D/run5.py 4 16 5 7b 17 $a 2 >> $D/run-$a.log 2>&1; echo "exit $?" >> $D/run-$a.log) & done; wait
