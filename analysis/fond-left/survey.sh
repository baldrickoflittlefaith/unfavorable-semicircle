#!/bin/bash
# bash survey.sh WORK PYTHON [rest]     WORK holds loop.f32 (fold.py). PYTHON needs torch and a GPU. Two programs at a time, about 3 GB of GPU memory. "rest" leaves out the four sounds done in the first run.
cd "$(dirname "$0")/../.."; W=$1; O=one-offs/second-channel; Y=archive-org/unfavorablesemicircle_201912/youtube2; export OPENBLAS_NUM_THREADS=1 D=1 NP=10
s() { nice "$PY" -B analysis/fond-left/search.py "$W/loop.f32" .125 16 "$@"; }; PY=$2; f() { ls -d "$@" | head -1; }
[ -z "$3" ] && s CREM="$(f $O/CREM-*)" MAX-TEND-voice="$(f $O/*MAX_TEND*)@0,30" LONE="$(f $O/LONE-*)" LOVE="$(f $O/LOVE-*)" > "$W/r0.txt" 2>&1
s HULL="$(f $O/*HULL-*)" LANYARD="$(f $O/*LANYARD-*)" WINGSET="$(f $O/WINGSET-*)" FEND-A="$(f $Y/FEND\ 1-*)@0,2.2" BROTHER-0="$(f $Y/*BROTHER\ 0-*)@0,120" RETIO="$(f $O/RETIO-*)" > "$W/r1.txt" 2>&1 &
s FOLD="$(f $O/*FOLD-*)" CRIMP="$(f $O/*CRIMP-*)" RESQEN="$(f $O/RESQEN-*)" SQEN=$O/SQEN.mp4 DELOCK="$(f one-offs/*/*DELOCK*.mp4)" REDLOC="$(f $O/REDLOC-*)" > "$W/r2.txt" 2>&1 &
wait; cat "$W"/r[012].txt
