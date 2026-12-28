#!/bin/sh
# run.sh PYTHON OUTDIR en_US.dic OURFILE : all steps in order. Written afterwards; the steps were run singly, and this script has not been run from start to finish. OURFILE: any compiled file over 84,000 bytes (two different .pyc files were used). OUTDIR: an empty folder.
cd "$(dirname "$0")" || exit 1; P="nice $1 -B"; O=$2; ulimit -v 6000000; export OMP_NUM_THREADS=1
$P edge.py > edge.txt
($P lines.py GOLDEN 5 200 1400 600 4000 600 9000 600; $P lines.py BROAD 200 5000 95 300 1500 300 2501 300; $P lines.py HULL 100 4000 .2 10; $P lines.py LOYAL 5 5000 64 300 1200 300; $P lines.py DIAGONAL 5 5000 85 100; $P lines.py CRIMP 5 15000 1 13) > lines.txt
$P grid.py GOLDEN 163.7533 1400 600 12; $P grid.py BROAD 4419.190 1500 100 8; $P grid.py HULL 1829.7224 .2 10 4
$P rule.py > rule.txt; $P steady.py > steady.txt; $P source.py "$O" > source.txt; $P joins.py > joins.txt
$P along.py BROAD 4419.19 66 30 > along-broad.txt; $P floor.py CLEAN 100 680 10; $P hull_parts.py > hull_parts.txt; sh drift.sh "$1" "$O" > drift.txt
$P read_hull.py "$O" "$4" > read_hull.txt; $P fours.py "$O" > fours.txt
$P crimp_right.py > crimp_right.txt; $P crimp_levels.py > crimp_levels.txt; $P crimp_word.py "$3" "$O" > crimp_word.txt; $P crimp_low.py "$O" > crimp_low.txt; $P crimp_near.py "$O" > crimp_near.txt
$P edge2.py "$O" "$4" > edge2.txt; $P fold_scaled.py > fold_scaled.txt; $P figure.py "$O"
