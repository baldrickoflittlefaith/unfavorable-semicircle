#!/bin/sh
# sh analysis/breadth-source/run.sh WORK TEXTURES PHOTOS PY TORCH BPYTHON   from the project folder. TEXTURES: work folder of analysis/brother-texture; PHOTOS: folder of public photographs; PY: numpy, scipy, numba, Pillow, matplotlib; TORCH: torch and a graphics card; BPYTHON: bpy 4.2.23.
# Written afterwards; the steps were run one by one. About 1 hour 50 minutes, of which coarse.py (the failed first stage A) takes 18.
set -e; D=analysis/breadth-source; W=$1; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
nice "$4" -B $D/pack.py "$W" "$2" "$3" > $D/pack.txt; nice "$6" -B $D/calc.py "$W" > $D/calc.txt
nice "$4" -B $D/controls.py "$W" > $D/controls.txt; nice "$5" -B $D/coarse.py "$W" > $D/coarse.txt; nice "$5" -B $D/judge_first.py "$W" > $D/result-A-first.txt
nice "$5" -B $D/exact.py "$W" controls > $D/exact-controls.txt; nice "$5" -B $D/exact.py "$W" > $D/exact.txt
nice "$4" -B $D/controls.py "$W" 2 > $D/controls2.txt; nice "$5" -B $D/cuts.py "$W" > $D/cuts.txt; nice "$5" -B $D/judge.py "$W" > $D/result.txt; nice "$5" -B $D/follow.py "$W" > $D/follow.txt; nice "$5" -B $D/late.py "$W" > $D/late.txt
