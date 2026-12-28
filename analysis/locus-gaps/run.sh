#!/bin/sh
# The whole study, from the project folder: sh analysis/locus-gaps/run.sh WORK     (WORK: an empty folder with 9 GB free; about 25 minutes)
# Needs 7z, ffmpeg, python3 with numpy and Pillow. Put together afterwards from the commands used; not run from start to end.
set -e
H=analysis/locus-gaps; W=$1; R="archive-org/unfavorable-semicircle-archive/Unfavorable Semicircle Archive.rar"; S="Unfavorable Semicircle Archive/Second YouTube"
mkdir -p "$W/rar" "$W/dec" $H/results
nice 7z e -y -bso0 -bsp0 -o"$W/rar" "$R" "$S/LOCUS series/*" "$S/DUAL series/*" "$S/FEND series/*" "$S/BREADTH series/*" "$S/♐STEM.mp4"
sh $H/probe.sh > $H/results/probe.txt
sh $H/decode_all.sh "$W/rar" "$W/dec" > $H/results/decode.txt 2>&1
nice python3 -B $H/runs.py "$W/dec" > $H/results/runs.txt
nice python3 -B $H/sound.py > $H/results/sound.txt
nice python3 -B $H/composite.py "$W/dec" > $H/results/composite.txt
nice python3 -B $H/dots.py "$W/dec" "$W/rar" > $H/results/dots.txt
nice python3 -B $H/short_runs.py "$W/dec" > $H/results/short_runs.txt
