#!/bin/bash
# bash analysis/belt-sound/run.sh WORK   (about 2.5 hours, mostly screen.py; WORK needs about 5 GB while whole.py runs, and can be deleted after)
set -e; W=$(realpath "$1"); cd "$(dirname "$0")"; ulimit -v 4000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P="nice python3 -I"
$P overview.py $W $W/overview-left.png 0
$P screen.py $W $W/sA.npz 0,1,2,4,5,6 & sleep 60; $P screen.py $W $W/sB.npz 9,14,15,16,18,19; wait
$P pairs.py $W > pairs.txt
$P overlap.py $W > overlap.txt
$P whole.py $W > whole.txt
$P overlap2.py $W > overlap2.txt
$P ends.py $W > ends.txt
$P seam.py $W > seam.txt
$P join.py $W > join.txt
$P window_profile.py $W 15 2 14677000
$P window_profile.py $W 2 9 1658485
