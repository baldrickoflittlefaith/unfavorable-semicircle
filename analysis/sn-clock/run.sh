#!/bin/sh
# run.sh WORK PYTHON HEADS : the commands in their order. Written afterwards; not run from start to finish. WORK: an empty folder. HEADS: public Unreal packages, used as bytes only.
# control_marks.py was run with the first program (judge); survey.py was first run with it too (CHECKS.txt).
export WORK=$1 HEADS=$3 OMP_NUM_THREADS=1; P="nice $2 -u -B"; cd "$(dirname "$0")"; mkdir -p "$1/au"
$P controls.py; $P control_marks.py > control_marks.txt
$P chirps.py > chirps.txt
$P controls.py positions; $P controls_again.py > controls_again.txt
$P survey.py BE; $P survey.py RATE; $P ladder.py > ladder.txt
for q in BE RATE; do $P follow.py survey-$q.tsv; $P verdict.py $q > verdict-$q.txt; mkdir -p "$1/$q"; cp "$1/values.pkl" "$1/pairs.pkl" "$1/groups.pkl" "$1/$q/"; done
$P known.py > known.txt; $P kinds.py > kinds.txt; $P rows.py > rows.txt; $P cross.py > cross.txt; $P figure.py clocks.png
