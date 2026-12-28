#!/bin/bash
R=$PWD
D=$R/analysis/order-and-copies/t-order; mkdir -p $D/$1-$2; cd $D/$1-$2; ulimit -v 3000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 python3 ../$1.py $R/analysis/videos.csv $2 $3 > out.txt 2>&1; echo "exit $? seconds $SECONDS" >> out.txt
