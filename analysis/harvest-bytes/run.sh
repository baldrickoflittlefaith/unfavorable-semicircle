#!/bin/bash
# From the project folder: bash analysis/harvest-bytes/run.sh WORK HARVESTMAP LIST PYTHON     About 2.5 hours, 1 GB in WORK, one process at a time.
# HARVESTMAP: WORK folder of analysis/harvest-map/run.sh (avg_early.npz, avg_late.npz). LIST: list.tsv of analysis/harvest-elsewhere. Written afterwards from the steps as they were run; not run from start to finish.
W=$(realpath "$1"); HM=$(realpath "$2"); LI=$(realpath "$3"); PY=$4; O="$PWD"; D="$O/analysis/harvest-bytes"; export OMP_NUM_THREADS=1 PYTHONPATH="$D"; mkdir -p "$W"; cd "$W"; py() { nice "$PY" -B "$@"; }
gcc -O3 -march=native -shared -fPIC -o adpcm.so "$D/adpcm.c" -lm; py "$D/points5k.py" "$(ls "$O"/one-offs/second-channel/*HARVEST-*.webm)" p.i16
py "$D/code_test.py" > "$D/code_test.txt"; py "$D/known_test.py" "$HM" > "$D/known_test.txt"; py "$D/known_test2.py" "$HM" > "$D/known_test2.txt"; py "$D/levels.py" > "$D/levels.txt"; py "$D/header.py" > "$D/header.txt"; py "$D/tune.py" "$HM"
py "$D/decode_all.py"; py "$D/summary.py" "$HM" "$D/harvest-layer-decoded.mp3" > "$D/summary.txt"; py "$D/slip.py" "$HM" > "$D/slip.txt"; py "$D/middle_test.py" > "$D/middle_test.txt"; py "$D/order.py" > "$D/order.txt"; py "$D/figure.py" "$HM" "$D/format.png"
py "$D/candidates.py" "$LI" "$O" > cand.tsv; awk -F'\t' 'NR==1||$3!="-"' cand.tsv > "$D/candidates.tsv"
