#!/bin/bash
# bash run.sh WORK PROJECT PYTHON    PYTHON: numpy, scipy, matplotlib, soundfile. About 1.5 hours, one process at a time. Written afterwards; not run from start to finish.
set -e; export OPENBLAS_NUM_THREADS=1; cd "$(dirname "$0")"; W=$1; P=$2; Y="nice $3 -B"; mkdir -p "$W"
$Y make.py "$W"; $Y dwvw.py "$W"; gcc -O3 -march=native -shared -fPIC -o "$W/adpcm.so" ../harvest-bytes/adpcm.c -lm
$Y run_tests.py "$W" > tests.tsv; $Y judge.py tests.tsv > table.txt; $Y spectrum.py "$W" > spectrum.txt
$Y mklist.py "$P" > list.tsv; $Y survey.py "$W" "$P" > survey.tsv; $Y summary.py survey.tsv > summary.txt
$Y followgsm.py "$W" "$P" > followgsm.txt; bash follow.sh "$W" "$P" "$3" > follow.txt
for s in s15adpcm s15filter s15match s15match2 s15flat s15undo; do $Y $s.py "$W" "$P" > $s.txt; done
$Y figure.py "$W" "$P" formats.png
