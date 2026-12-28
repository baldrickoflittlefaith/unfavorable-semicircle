#!/bin/sh
# Repeats everything, from the project folder: sh analysis/dual-two-reliefs/run.sh SCRATCH PYTHON     (about 45 minutes, one process at a time, needs ffmpeg with libvpx, numpy, scipy, Pillow, matplotlib)
# SCRATCH: an empty folder outside the project. planted.tsv is written anew.
S=$1; P="nice -n 19 $2 -B"; D=analysis/dual-two-reliefs; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; quiet() { grep -v '^neighbours\|^cubes\|^volumes\|^separate'; }
head -1 $D/planted.tsv > "$S/head"; cp "$S/head" $D/planted.tsv; n=1
for k in 1 2 3 4 5 6 7 8 9 10; do $P $D/plant.py "$S" $k $n > "$S/plant-$k.log" || exit 1; n=$(sed -n 's/^NEXT //p' "$S/plant-$k.log"); done
for t in stack two-relief; do for p in 0 1 2 3 4 5 6 7 8 9 10 11 12; do $P $D/whole.py "$S" $t $p; done; $P $D/whole.py "$S" $t join; done > $D/whole.txt
$P $D/dual.py "$S" | quiet > $D/dual.txt; $P $D/look.py "$S" > $D/look.txt; $P $D/figure.py "$S" > /dev/null
