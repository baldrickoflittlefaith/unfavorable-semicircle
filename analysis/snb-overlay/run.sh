#!/bin/sh
# run.sh WORK AU TEXT PY PYTORCH : the commands in their order. Written afterwards; not run from start to finish.
# WORK empty folder; AU the soundtracks as made by analysis/sn-clock/lib.py (load); TEXT all.pkl of analysis/belt-text; PY scipy; PYTORCH torch with a graphics card
export WORK=$1 AU=$2 TEXT=$3 OMP_NUM_THREADS=2; P="nice $4 -B"; T="nice $5 -W ignore -B"; cd "$(dirname "$0")"
$P prep.py > prep.txt; $T dedupe.py > dedupe.txt; $P plant.py > plant.txt; $T known.py > known.txt
for w in PL6 PL0 PL-6 PL-12 back other real; do $T other_way.py $w >> other_way.txt; done   # search B
for w in back other real; do $T search.py $w >> search.txt; done                            # search A
$T tally.py > tally.txt; $P rates.py > rates.txt; $P confirm.py > confirm.txt; $P confirm.py random > confirm-random.txt; $T eight.py > eight.txt; $5 -B figure.py overlay.png
