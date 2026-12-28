#!/bin/bash
# From the project folder: bash analysis/vox-search/run.sh WORK HARVESTBYTES PYTHON      About 3 hours, one process, under 3 GB. PYTHON: numpy, scipy, matplotlib; also ffmpeg, gcc.
# HARVESTBYTES: work folder of analysis/harvest-bytes/run.sh (num.npy, err.npy). Written afterwards from the steps as they were run; not run from start to finish.
W=$(realpath "$1"); HB=$(realpath "$2"); PY=$3; D=analysis/vox-search; A=archive-org/unfavorablesemicircle_201912/youtube2; export OMP_NUM_THREADS=1; ulimit -v 6000000; mkdir -p "$W"; p() { nice "$PY" -B "$@"; }
gcc -O3 -march=native -shared -fPIC -o "$W/adpcm.so" analysis/harvest-bytes/adpcm.c -lm; p $D/make.py "$W"
p $D/scan.py "$W" "$W/controls.tsv" "$W"/ours/*; p $D/table.py "$W/controls.tsv" all > $D/controls.txt                                  # what each test sees
p $D/scan.py "$W" "$W/scan.tsv" analysis/side-difference/list.tsv; p $D/table.py "$W/scan.tsv" > $D/listed.txt                           # A, B, C
p $D/clean_left.py $A/*CLEAN\ 0-*.webm > $D/clean_left.txt   # rise.py: withdrawn test, see CHECKS.txt; its runs are in rise.txt
BACK=1 p $D/scan.py "$W" "$W/back.tsv" $A/*SLIM\ [01]-*.webm "$W"/ours/vox_{overloaded1_285_soft,quiet_5000_smooth,program_5000_smooth,packed_5000_smooth}.webm; p $D/table.py "$W/back.tsv" all > $D/backwards.txt
for n in 0 1; do p $D/second.py $A/*SLIM\ $n-*.webm 1; done > $D/second.txt; p $D/second.py one-offs/second-channel/*HARVEST-*.webm 0 >> $D/second.txt; for q in vox_overloaded1_5000_straight ima_overloaded1_5000_straight vox_overloaded1_285_soft ima_overloaded1_285_soft plain_overloaded1_5000_straight; do p $D/second.py "$W/ours/$q.webm" 0; done >> $D/second.txt; p $D/second.py $A/*CLEAN\ 0-*.webm 0 >> $D/second.txt
for m in states join usual sweep; do p $D/compare.py "$W" "$HB" $m > $D/$m.txt; done; p $D/reach.py "$W" "$HB" > $D/reach.txt         # E, F (the sweep of the half sum was stopped, see CHECKS.txt)
p $D/others.py "$W" "$W/scan.tsv" "$W/others.tsv"; p $D/others_table.py "$W/others.tsv" > $D/others.txt                                  # D
p $D/figure.py "$W/controls.tsv" "$W/scan.tsv" $D/tone-heights.png
