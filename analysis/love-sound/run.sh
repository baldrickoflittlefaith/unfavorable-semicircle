#!/bin/bash
# bash analysis/love-sound/run.sh WORK PYTHON     PYTHON must have numpy, scipy, matplotlib. WORK is an empty folder.
# About 20 minutes, 2 busy programs, under 4 GB of memory. Also needs ffmpeg, lame and fluidsynth.
set -e; ulimit -v 4000000; export OPENBLAS_NUM_THREADS=1
H=$(cd "$(dirname "$0")" && pwd); P=$H/../..; mkdir -p "$1"; W=$(cd "$1" && pwd); Y="nice $2 -I"
$Y "$H/sounds.py" "$W"
ffmpeg -v error -y -i "$P/one-offs/second-channel/LOVE-y7FTAXLzWzg.webm" -map 0:a -f f32le "$W/LOVE.f32"
for i in 0 1; do $Y "$H/measure.py" "$W" "$P/analysis/season15/inputs/noise.pkl" $i > "$W/m$i.tsv" & done; wait
(head -1 "$W/m0.tsv"; cat "$W"/m?.tsv | grep -v ^sound | sort) > "$W/measures.tsv"
cd "$W"; M=(LOVE.f32 {saints,joy,greensleeves,homesick,speech}_{0,60}_mp3vorbis.f32); R=(LOVE.f32 {saints,joy,speech}_60_mp3vorbis.f32)
$Y "$H/song.py" "${M[@]}" > song.tsv
$Y "$H/broken.py" "$W" > broken.txt
$Y "$H/gain.py" "$W" > gain.txt
$Y "$H/repeat.py" "${R[@]}" > repeat.txt
$Y "$H/again.py" LOVE.f32 saints_60_mp3vorbis.f32 speech_60_mp3vorbis.f32 > again.txt
$Y "$H/tune.py" LOVE.f32 tune.png > tune.txt
$Y "$H/clean.py" LOVE.f32 "$W" love-cleaned.mp3
$Y "$H/others.py" > others.tsv
