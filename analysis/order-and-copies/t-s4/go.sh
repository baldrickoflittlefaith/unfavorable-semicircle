#!/bin/bash
R=$PWD
D=$R/analysis/order-and-copies/t-s4; export S2_TMP=$D/s2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd $D
for a in 0 1 2; do (ulimit -v 3000000; nice -n 10 python3 -B runp.py 1199 $a 3 > p$a.log 2>&1; echo "exit $?" >> p$a.log) & done
cd $R; PYTHONPATH=analysis/straighten4 nice -n 10 python3 -B $D/runn.py > $D/n.log 2>&1; echo "exit $?" >> $D/n.log
wait
