#!/bin/zsh
# From the project folder: zsh analysis/harvest-map/run.sh WORK PYTHON SPEECH.wav     (WORK: empty folder, 4 GB. PYTHON: numpy, scipy, matplotlib. SPEECH: any public speech. About 1.5 hours on a busy machine)
# Written afterwards from the steps as they were run; not run from start to finish. Needs copies.npz from analysis/harvest-notes/align.py in WORK.
W=$1; PY=$2; SP=$3; export OMP_NUM_THREADS=1; ulimit -v 6000000; py() { nice $PY -B $@ }
ffmpeg -nostdin -v error -i $(ls $PWD/one-offs/second-channel/*HARVEST-*.webm) -map 0:a:0 -ac 1 -f s16le $W/h44.s16; cd analysis/harvest-map
py prep.py $W; py pairs.py $W 0 & py pairs.py $W 1; wait
py runs.py $W map.tsv > runs.txt; py layers.py map.tsv 20 > layers.txt; py links.py map.tsv layers.json > links.txt; py mapfig.py layers.json map.png > table.txt
py average.py $W layers.json > average.txt; py ends.py $W > ends.txt; py tones.py $W > tones.txt; py maintones.py $W > maintones.txt
py thumps.py $W $W/copies.npz > thumps.txt; py thumps2.py $W $W/copies.npz > thumps2.txt; py thumps3.py $W > thumps3.txt
py hum.py $W > hum.txt; py edge.py $W > edge.txt; py what.py $W ../voice-page/full-reading.mp3 $SP > what.txt; py make.py $W
