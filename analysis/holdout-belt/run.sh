#!/bin/sh
# run.sh WORK BELTWORK SCRATCH PYTHON : all steps in order. WORK: empty folder. BELTWORK: folder of analysis/belt-text/run.sh (groups.pkl, strands.pkl). SCRATCH: folder with the public Unreal packages.
W=$1; B=$2; export OMP_NUM_THREADS=1; X="nice $4 -B"; cd "$(dirname "$0")"; T=../holdout-source/points.tsv; A="$B/groups.pkl $B/strands.pkl $T"
nice python3 -I public_index.py $W/pub.pkl $3/brother-texture $3/ue4 $3/unreal-work $3/belt-unreal $3/hull-blueprint > public_index.txt
$X entry_numbers.py $A $W/pub.pkl $W/numbers.pkl > entry_numbers.txt; $X overlay.py $A $W/overlay.pkl > overlay.txt; $X public.py $A $W/overlay.pkl $W/pub.pkl > public.txt
$X compare_numbers.py $A $W/cn.pkl > compare_numbers.txt; $X pieces.py $A $W/pub.pkl > pieces.txt; $X power.py $A $W/pub.pkl $W/cn.pkl > power.txt; $X last.py $A $W/cn.pkl > last.txt; $X extend.py $A $W/pub.pkl > extend.txt
