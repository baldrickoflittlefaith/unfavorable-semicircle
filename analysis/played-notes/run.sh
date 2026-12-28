#!/bin/bash
# bash analysis/played-notes/run.sh WORK PYTHON SOUNDFONT TALK     from the project folder; about an hour with two processes, under 3 GB each, WORK takes 6 GB
# PYTHON: numpy, scipy, matplotlib. Needs ffmpeg, fluidsynth, rubberband, espeak-ng, lame in ffmpeg. SOUNDFONT: any General MIDI bank; the gate used the "emergency" bank that Java makes. TALK: folder of the Buckeye corpus.
# Written afterward from the steps as run; not run from start to finish. The made files are drawn from the programs of the computer, so they differ elsewhere. The unexplained sounds are not measured, because the gate failed.
set -e; H=analysis/played-notes; W=$1; Y="nice -n 19 $2 -B"; export OMP_NUM_THREADS=1
$Y $H/decode.py $W $H/list-building.txt; $Y $H/decode.py $W $H/list-gate.txt
for p in 0 1; do $Y $H/gate.py $W $3 $4 $p 2 > $W/made-$p.tsv & done; wait
for p in 0 1; do $Y $H/measure.py $W/dec $p 2 $(cut -d' ' -f1 $H/list-gate.txt) > $W/real-$p.tsv & done; wait
$Y $H/measure.py $W/dec 0 1 $(cut -d' ' -f1 $H/list-building.txt) > $W/building.tsv
# the rows were then sorted and given a heading: gate-made.tsv, gate-real.tsv, building-real.tsv
$Y $H/figure.py
