#!/bin/bash
# bash run.sh WORK PYTHON : WORK is a folder with 3 GB free, PYTHON has numpy, scipy and Pillow. Put together afterwards; not run from start to finish.
set -e; cd "$(dirname "$0")"; export HELD=$1 OMP_NUM_THREADS=1; V="nice $2 -B"; P="Unfavorable Semicircle Archive"; Y="$P/Second YouTube"; mkdir -p "$HELD/arc"
7z x -y "../../archive-org/unfavorable-semicircle-archive/$P.rar" "-o$HELD/arc" "$P/Stabilitory Newing/*" "$Y/♐*.mp4" "$Y/BRILL series/♐ BRILL 49999.mp4" "$Y/BROTHER series/♐BROTHER 31.*" > /dev/null
$V select_videos.py > selection.tsv
rm -f steps.tsv; $V steps.py steps.tsv; $V steps_cut.py > steps-cut.tsv
$V order.py > order.txt; $V clean.py > clean.txt; $V crimp.py > crimp.txt
$V phase.py > phase.txt; $V harmonic.py > harmonic.txt; $V draw_lanyard.py
$V delock.py > delock.txt; $V mosaic.py > mosaic.txt; $V cells.py > cells.txt; $V blend.py > blend.txt; $V layers.py > layers.txt; $V one.py > one.txt; $V search.py > search.txt; $V slant.py > slant.txt; $V second_check.py > second_check.txt
$V draw.py
