#!/bin/bash
# bash analysis/stretching/run.sh WORK PYTHON     WORK: empty folder, under 1 GB. PYTHON: numpy, scipy, matplotlib. About 1.5 hours, two programs at a time.
# Needs ffmpeg, soundstretch, rubberband, fluidsynth, espeak-ng. Written afterwards from the steps as they were run; not run from start to finish.
set -e; ulimit -v 6000000; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; H=$(cd "$(dirname "$0")" && pwd); W=$1; Y="nice $2 -IB"
$Y $H/make.py $W sources
for w in "known.py $W test" "known2.py $W"; do n=${w%%.py*}; f=test.tsv; [ $n = known2 ] && f=test2.tsv; $Y $H/$w 0 > $W/$n.0 & $Y $H/$w 1 > $W/$n.1; wait; sort $W/$n.0 $W/$n.1 > $H/$f; done
$Y $H/known_summary.py $H/test.tsv $H/test2.tsv > $H/known.txt
bash $H/run_real.sh $W $2; bash $H/undo.sh $W $2 > $H/undo.txt; $Y $H/undo_check.py $W > $H/undo_check.txt
$Y $H/harvest_steps.py > $H/harvest_steps.txt; $Y $H/limit_extra.py $W > $H/limit_extra.txt
for p in "4 2048" "8 2048" "20 2048" "8 4096"; do set -- $p; $Y $H/paulpairs.py $W $W/pp $1 $2; for s in changes addition control; do $Y $H/../limit-copies/$s.py $W/pp > $H/pairs_x$1_step$2_$s.txt; done; done
$Y $H/figure.py $W $H/marks.png
