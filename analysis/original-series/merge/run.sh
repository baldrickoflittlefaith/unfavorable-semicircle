#!/bin/sh
# Repeats everything here, about 40 minutes, most of it the controls. Needs numpy, Pillow and gcc. Run from the project folder: sh analysis/original-series/merge/run.sh
# Inputs: listed in analysis/inputs/season-7-merge.tsv. The plan and pass marks are in plan.txt.
set -e
ulimit -v 3000000
d=analysis/original-series/merge
export ALIGN_SO="$(mktemp -d)/align.so"
for x in align overlap clock pauses merge; do nice python3 -I $d/$x.py > $d/$x.txt; done
for x in controls opening season7; do nice python3 -I $d/width.py $x > $d/$x.txt; done
for x in track others check straighten; do nice python3 -I $d/more.py $x > $d/$x.txt; done
