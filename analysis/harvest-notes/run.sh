#!/bin/zsh
# From the project folder: zsh analysis/harvest-notes/run.sh WORK PYTHON     (PYTHON needs numpy, scipy, matplotlib; about 1.5 hours and 1 GB)
W=$1; PY=$2; P=$PWD; export OMP_NUM_THREADS=1; ulimit -v 6000000; py() { nice $PY -B $@ }
H=$(ls $P/one-offs/second-channel/*HARVEST*.webm); A="$P/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube"; cd analysis/harvest-notes
[ -f $W/harvest8k.s16 ] || ffmpeg -nostdin -v error -i $H -map 0:a:0 -ar 8000 -ac 1 -f s16le $W/harvest8k.s16
py repeats.py $W/harvest8k.s16 ../signals/part2/harvest_avg_average.wav > repeats.txt; py extent.py $W/harvest8k.s16 > extent.txt; py align.py $H $W/copies.npz > align.txt
py notes.py $W/copies.npz > notes.txt; py growth.py $W/copies.npz > growth.txt; py pitch.py $W/copies.npz > pitch.txt; py times.py $W/copies.npz > times.txt; py scale.py $W/copies.npz > scale.txt
py second.py $W/harvest8k.s16 $W/second.png > second.txt; py make.py $W/copies.npz $W
py speeds.py $W/harvest8k.s16 plain 100 > speeds.txt; py speeds.py $W/harvest8k.s16 near 20 >> speeds.txt; py speeds.py $W/harvest8k.s16 near 0 >> speeds.txt
py tunes.py check $P/one-offs/second-channel/REDLOC*.webm $P/one-offs/first-channel/*DELOCK*.mp4 > tunes-check.txt
py tunes.py "NODE melody" "$A/♐NODE.mp4" 8217 14 200 > tunes.txt; py tunes.py RUN "$A/♐RUN.mp4" 0 600 200 >> tunes.txt
py tunes.py LOVE $P/one-offs/second-channel/LOVE*.webm 0 600 200 >> tunes.txt; py tunes.py DELOCK $P/one-offs/first-channel/*DELOCK*.mp4 0 1000 200 >> tunes.txt
