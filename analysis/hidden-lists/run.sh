#!/bin/sh
# Put together afterwards; the lines were run one by one. From the project folder: sh analysis/hidden-lists/run.sh PYTHON
export OMP_NUM_THREADS=1; D=analysis/hidden-lists; P="nice $1 -B"
$P $D/scan.py 0 1 > $D/scan-all.txt; grep -E 'YES$|^list' $D/scan-all.txt > $D/scan-passed.txt
for s in follow follow2 coherent brother2b rivals plant panels plant2 drops; do $P $D/$s.py > $D/$s.txt; done
