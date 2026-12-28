#!/bin/bash
# The ordered recording, all steps.  bash o_run.sh PYTHON SPEECHPYTHON BUCKEYE   with ORDER, SIDES, WORK set as o_lib.py says.  Put together afterwards from the steps as run; not run from start to finish.
# PYTHON: numpy, scipy, torch. SPEECHPYTHON: also silero_vad. BUCKEYE: folder with s03.zip and so on. o_feat.py takes about 15 minutes with two processes, o_search.py 7 minutes with a graphics card.
set -e; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P() { nice "$Y" -B "$@"; }; Y=$1
P o_joins.py > o_joins.txt; P o_best.py > o_best.txt; P o_sections.py > o_sections.txt; P o_rhythm.py > o_rhythm.txt; P o_kind.py "$3" > o_kind.txt; P o_side.py > o_side.txt; P o_rest.py > o_rest.txt; P o_rest2.py > o_rest2.txt
{ for a in 85 150; do echo "searched from $a Hz, one octave"; P o_pitch.py $a; done; } > o_pitch.txt
P o_shape.py "$3" > o_shape.txt; P o_shape.py "$3" strict > o_shape_strict.txt; P o_word.py > o_word.txt; nice "$2" -B o_speech.py "$3" > o_speech.txt 2> /dev/null
P o_feat.py 0 2 & P o_feat.py 1 2; wait; P o_search.py 2> /dev/null > o_search.txt; P o_search_574016.py > o_search_574016.txt
