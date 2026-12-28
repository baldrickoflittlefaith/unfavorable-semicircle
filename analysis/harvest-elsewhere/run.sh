#!/bin/bash
# From the project folder: bash analysis/harvest-elsewhere/run.sh WORK HARVESTMAP PYTHON UNSTRETCHED      About 3 hours with two processes, 17 GB in WORK. PYTHON: numpy, scipy, matplotlib; also ffmpeg.
# HARVESTMAP: the WORK folder of analysis/harvest-map/run.sh (avg_long.npz, avg_early.npz, avg_late.npz). UNSTRETCHED: the work folder of analysis/unstretched/run.sh (neo.flac, form0-2.flac).
# Written afterwards from the steps as they were run; not run from start to finish. The order of the wave search was split by hand to use two processes.
export HE=$1 HM=$2 OMP_NUM_THREADS=1; PY=$3; U=$4; ulimit -v 6000000; mkdir -p "$HE"; H=$(ls "$PWD"/one-offs/second-channel/*HARVEST-*.webm); O="$PWD/one-offs"; cd analysis/harvest-elsewhere; p(){ nice "$PY" -B "$@"; }
{ cat ../side-difference/list.tsv; printf 'rNEO\t30\t2\t0\t%s/neo.flac\nrFORM0\t897\t1\t0\t%s/form0.flac\nrFORM1\t897\t1\t0\t%s/form1.flac\nrFORM2\t897\t1\t0\t%s/form2.flac\n' "$U" "$U" "$U" "$U"; } | sort -t$'\t' -k2,2n > "$HE/list.tsv"
bash controls.sh "$H"; p prep.py "$HE/list.tsv" 0 2 & p prep.py "$HE/list.tsv" 1 2; wait; p prep.py "$HE/ctl.tsv" 0 1; cat "$HE/list.tsv" "$HE/ctl.tsv" > "$HE/list2.tsv"
ffmpeg -nostdin -v error -y -i "$H" -map 0:a:0 -ac 1 -f s16le "$HE/h44.s16"
p places.py > places.tsv; p sameplay.py places.tsv > plays.tsv; p edges.py plays.tsv > edges.txt; p passages.py plays.tsv > passages.txt; p grids.py plays.tsv edges.txt > grids.txt       # B1, B2
p hiss.py > hiss.txt; p clipped.py > clipped.txt                                                                                                                     # B3
touch "$HE"/wave{0,1}.tsv "$HE"/slow{0,1}.tsv; for i in 0 1; do p wavetest.py "$HE/list.tsv" $i 2 "$HE/wave$i.tsv" & done; wait; p wave_summary.py "$HE/list.tsv" "$HE"/wave[01].tsv > wave.txt      # A1
for i in 0 1; do SPEEDS=2.0503 p wavetest.py "$HE/list.tsv" $i 2 "$HE/slow$i.tsv" & done; wait; p wave_summary.py "$HE/list.tsv" "$HE"/slow[01].tsv > wave-at-2.05.txt
p depth100.py > depth100.txt; p speed.py "$HE/list2.tsv" 0 1 "$HE/speed.tsv"; p speed_summary.py "$HE/list.tsv" "$HE/speed.tsv" > speed.txt; p leads.py "$HE/list.tsv" "$HE/speed.tsv" > leads.txt; p clips.py "$HE/list.tsv" > clips.txt     # A2. clips.py takes about an hour; clips_gpu.py does the same on a graphics card in 25 minutes, and is what was used
p redloc.py > redloc.txt; p redloc2.py > redloc2.txt; p delock.py > delock.txt; p coherence.py > coherence.txt; p figure.py
p second_check.py "$H" "$O"/second-channel/REDLOC-*.webm "$O"/first-channel/*DELOCK-*.mp4 > second_check.txt
p clip_leads.py "$HE/list.tsv" > clip_leads.txt; p handshake.py > handshake.txt; p slow72.py > slow72.txt; p slow_check.py "$H" harvest-sped-up-70.56-times.mp3 > slow_check.txt
