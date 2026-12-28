#!/bin/sh
# run.sh WORK PYTHON TORCHPYTHON: the commands in the order used, from the project folder. Written afterwards; not run from start to finish. WORK: an empty folder.
W=$1; P="nice $2 -B"; T="nice $3 -B"; D=analysis/table-rows; L=analysis/side-difference/list.tsv; export PYTHONPATH=$D
$P $D/controls.py $W                     # our own test sounds
$P $D/season15.py $W                     # season 15's noises
$T $D/run.py $W/controls.jsonl $W/ours/*; $P $D/judge.py $W/controls.jsonl $W/truth.tsv > $W/controls.txt
$T $D/run.py $W/noises.jsonl $W/noises/*; $P $D/judge.py $W/noises.jsonl > $W/noises.txt
$T $D/run.py $W/all.jsonl $L             # all 581 soundtracks, about 2.5 hours; continues if stopped. The search of the missed ends (ends.py) is no longer needed with the corrected lib.py
grep -v HARVEST-Zi0 $W/all.jsonl > $W/merged.jsonl
$P $D/judge.py $W/merged.jsonl > $W/listed.txt
$P $D/classify.py $W/merged.jsonl > $W/classify.txt
BACK=1 $T $D/run.py $W/back.jsonl brine/BRINE\ 12-* brine/BRINE\ 3-* brine/BRINE\ 4-* one-offs/second-channel/*BRILL\ 49999-D9*
$P $D/both_ways.py $W/merged.jsonl $W/back.jsonl
$P $D/copies.py                          # BRINE 12
$P $D/whole.py $W/merged.jsonl BROAD 4419.2; $P $D/whole_blind.py $W/merged.jsonl; $P $D/map.py $W/merged.jsonl "BROAD 0" 4419.2
F="one-offs/second-channel/*HULL-*"; for b in "" 1; do export BACK=$b; $P $D/given_rate.py "$F" L 1829.76 1 8; $P $D/given_rate.py "$F" L 1829.76 1 8 1024; $P $D/given_rate.py "$F" L 1829.76 16 20.2; done; unset BACK
$P $D/unreal_rows.py "BELT 20.mp4" L 274.46 275.20 5.2625; $P $D/genuine.py
$P $D/unreal_scan.py $W/merged.jsonl BELT BROTHER RATE COEF GEN.mp4 CRIMP DIAGONAL FOLD LOYAL MOTH NEO REDLOC DELOCK LANYARD TG60 PORT BRINE BRILL OUS_ RECOVER
$P $D/figure.py; $P $D/figure_belt.py
