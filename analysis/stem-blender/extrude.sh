#!/bin/sh
# sh analysis/stem-blender/extrude.sh WORK BLENDER_PYTHON PROCESSES   8 runs a process (memory doubles with every run after about ten, inside the editor operator), 3 GB cap, one at a time
ulimit -v 3000000; export OMP_NUM_THREADS=1 MALLOC_ARENA_MAX=2; rm -f "$1/extrude.jsonl"
for i in $(seq 1 "$3"); do nice "$2" -B analysis/stem-blender/extrude.py "$1" 8 "$i" "$1/extrude.jsonl" 2>&1 | grep -E "peak|Error|error" ; done
python3 analysis/stem-blender/extrude_sum.py "$1/extrude.jsonl" > analysis/stem-blender/extrude.txt
