#!/bin/sh
# run.sh PY REFS SILERO : the commands in their order. Written afterwards; not run from start to finish. About 3 hours, two processes at most, under 3 GB each.
# PY python with scipy, onnxruntime, matplotlib; REFS refs.pkl made by prep.py and dedupe.py of analysis/snb-overlay; SILERO silero_vad.onnx of silero-vad 6.3. WORK may name the scratch folder.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; P="nice $1 -B"
$P validate.py > validate.txt; $P prep.py "$2" > prep.txt; $P notes.py > notes.txt; $P sample.py > sample.txt; $P values.py > values.txt; $P count.py > /dev/null; $P count_fit.py > count_fit.txt; $P count2.py > count2.txt
$P belt0_rows.py > belt0_rows.txt; $P belt0_step.py > belt0_step.txt; $P values_all.py > values_all.txt; $P same.py > same.txt; $P raster.py > raster.txt; $P elsewhere.py > elsewhere.txt; $P check_posted.py > check_posted.txt; $P clips.py; $P figure.py
$P plant.py; $P search.py plant; $P tally_plant.py > tally_plant.txt; for i in 0 1; do $P search.py back $i/2; $P search.py real $i/2; done; $P tally.py > tally.txt; $P speech.py "$3" > speech.txt
# sample_find.py was stopped after two sides (sample_find.txt) and is not part of the result
