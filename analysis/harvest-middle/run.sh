#!/bin/bash
# From the project folder: bash analysis/harvest-middle/run.sh WORK HARVESTMAP HARVESTELSE PYTHON TORCHPYTHON      About 45 minutes, 17 GB in WORK, 3 GB of graphics memory.
# HARVESTMAP, HARVESTELSE: the WORK folders of analysis/harvest-map/run.sh (avg_*.npz) and analysis/harvest-elsewhere/run.sh (list.tsv, f/).
# Written afterwards from the steps as they were run; not run from start to finish. The network is taught from a random start, so its numbers move a little.
W=$(realpath "$1"); HM=$(realpath "$2"); E=$(realpath "$3"); PY=$4; TP=$5; O="$PWD"; D="$PWD/analysis/harvest-middle"; export HM HE="$W" OMP_NUM_THREADS=1 PYTHONPATH="$D"; mkdir -p "$W/w"; cp "$E/list.tsv" "$W"; ln -sfn "$E/f" "$W/f"
nice ffmpeg -nostdin -v error -y -threads 1 -i "$(ls "$O"/one-offs/second-channel/*HARVEST-*.webm)" -map 0:a:0 -ac 1 -f s16le "$W/h44.s16"; cd "$W"
nice "$PY" -B "$D/points.py" > "$D/points.txt"
nice "$TP" -B "$D/reader.py" > "$D/reader.txt" 2>/dev/null; nice "$PY" -B "$D/reader_test.py" > "$D/reader_test.txt"
nice "$PY" -B "$D/shapes.py" > "$D/shapes.txt"; nice "$PY" -B "$D/describe.py" > "$D/describe.txt"; nice "$PY" -B "$D/figure.py" . "$D/middle.png"
while IFS=$'\t' read -r k d ch x f; do case "$f" in /*) g="$f";; *) g="$O/$f";; esac; [ "$ch" -gt 2 ] && ch=2; nice ffmpeg -nostdin -v error -y -threads 1 -i "$g" -map 0:a:0 -ac $ch -ar 2000 -f f32le "w/$k.f32"; done < list.tsv
nice "$TP" -B "$D/search_loud.py" list.tsv read.npy > loud.tsv; nice "$PY" -B "$D/loud_summary.py" > "$D/loud.txt"
nice "$TP" -B "$D/search_wave.py" list.tsv read.npy > wave.tsv; nice "$PY" -B "$D/wave_summary.py" > "$D/wave.txt"
nice "$PY" -B "$D/listen.py" "$D/middle-sped-up.mp3"
nice "$PY" -B "$D/follow.py" 7958.6185 10544.0740 11354.4410 4506.119 > "$D/follow.txt"; FROM=0 LAST=490 nice "$PY" -B "$D/follow.py" 7784.1185 10369.574 11179.941 4331.619 > "$D/follow-whole.txt"      # starts taken from wave.tsv
"$PY" -c 'import numpy as np; x=np.memmap("h44.s16",np.int16,"r"); a=int(round(7784.1185*44100)); np.save("play.npy",x[a:a+496*44100].astype(np.float32))'; export PLAY=1
nice "$TP" -B "$D/search_loud.py" list.tsv play.npy > loud2.tsv; nice "$TP" -B "$D/search_wave.py" list.tsv play.npy > wave2.tsv
mkdir -p s2; cp list.tsv s2; mv loud2.tsv s2/loud.tsv; mv wave2.tsv s2/wave.tsv; cd s2; "$PY" -B "$D/loud_summary.py" > "$D/loud-from-play.txt"; "$PY" -B "$D/wave_summary.py" > "$D/wave-from-play.txt"
