#!/bin/bash
# bash run.sh WORK SOUNDS PYTHON TORCHPYTHON    PYTHON: numpy, scipy, matplotlib. TORCHPYTHON: torch and a GPU. SOUNDS: see controls.py. The search takes most of the time.
set -e; export OPENBLAS_NUM_THREADS=1; cd "$(dirname "$0")/../.."; H=analysis/fond-left; W=$1; S=$2; Y="nice $3 -B"; T="nice $4 -B"; Y2=archive-org/unfavorablesemicircle_201912/youtube2; O=one-offs/second-channel; mkdir -p "$W"
ffmpeg -v error -y -i "$Y2/FOND 0-3a9LSIXuKNc.webm" -map 0:a -f f32le "$W/fond.f32"
$Y $H/controls.py "$W" "$S"
A=(FOND-left="$W/fond.f32:2:0" FOND-right="$W/fond.f32:2:1:-0.55"); for n in held1000 held7350 smooth100 smooth800 noise alsavoice alsavoice-slow8 saints saints-slow8; do A+=("$n=$W/$n.f32"); done
$Y $H/clock.py "${A[@]}" > $H/clock.txt
$Y $H/repeats.py "$W/fond.f32" > $H/repeats.txt
$Y $H/fold.py "$W/fond.f32" "$W/loop.f32" > $H/fold.txt
$Y $H/character.py "$W" "$S" > $H/character.txt
$Y $H/rows.py "$W" > $H/rows.txt
$Y $H/maxtend.py "$W/fond.f32" $O/*MAX_TEND* "$Y2/FEND 1-1drsLS0XB4w.webm" > $H/maxtend.txt
$Y $H/figure.py "$W" $H/repeat.png
[ -n "$SKIP_SEARCH" ] && exit
$Y $H/known.py "$W" CREM8 $O/CREM-XCDr5WjuMbw.webm 20 25 8.123; $Y $H/known.py "$W" LOVE2 $O/LOVE-y7FTAXLzWzg.webm 20 60 2.328
D=1 NP=10 $T $H/search.py "$W/known-CREM8.f32" 5 12 CREM=$O/CREM-XCDr5WjuMbw.webm > $H/known.txt
D=1 NP=10 $T $H/search.py "$W/known-LOVE2.f32" 1.5 4 LOVE=$O/LOVE-y7FTAXLzWzg.webm >> $H/known.txt
bash $H/survey.sh "$W" "$4" > $H/survey.txt
