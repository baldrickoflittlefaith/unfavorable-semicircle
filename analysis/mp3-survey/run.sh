#!/bin/bash
# About 2 hours on a busy computer.
# bash analysis/mp3-survey/run.sh WORK PYTHON     PYTHON must have numpy. WORK is a folder for temporary files (under 100 MB).
# 3 busy programs, under 4 GB of memory each. Needs ffmpeg, lame, fluidsynth, espeak-ng, gcc.
set -e; H=$(cd "$(dirname "$0")" && pwd); ulimit -v 4000000; export OPENBLAS_NUM_THREADS=1; Y="nice $2 -IB"
[ -f "$H/inventory.tsv" ] || $Y "$H/inventory.py" > "$H/inventory.tsv"
bash "$H/runknown.sh" "$1" "$2"; $Y "$H/known_summary.py" > "$H/known.txt"
W=$(cd "$1" && pwd); export GRIDSO="$W/grid.so"
for i in 0 1 2; do $Y "$H/survey.py" $i 3 > "$W/survey.$i" & done; wait; sort "$W"/survey.? > "$H/survey.tsv"
rm -f "$H/whole.tsv"; $Y "$H/table.py" > "$H/table.txt"
for i in 0 1 2; do $Y "$H/whole.py" "$W" known $i > "$W/wk.$i" & done; wait; sort -t$'\t' -k2,2 -k1,1n "$W"/wk.? > "$H/wholeknown.tsv"
for i in 0 1 2; do $Y "$H/whole.py" "$W" sounds $i > "$W/ws.$i" & done; wait; sort "$W"/ws.? > "$H/whole.tsv"
$Y "$H/table.py" > "$H/table.txt"; $Y "$H/again.py" "$W" > "$H/again.txt"; $Y "$H/short.py" "$W" > "$H/short.txt"
