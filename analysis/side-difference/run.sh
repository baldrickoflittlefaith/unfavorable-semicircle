#!/bin/bash
# All of it:  bash analysis/side-difference/run.sh WORKFOLDER PYTHON [after]     about an hour with two processes, 30 MB. PYTHON needs numpy, scipy and Pillow. "after" leaves out the scan.
# list.tsv is depth-elsewhere/list.tsv plus the two joined DEPTH files. Marks and what was changed on the way: CHECKS.txt.
W=$1; V=$2; cd "$(dirname "$0")"; ulimit -v 6000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; C="nice $V -I -B"; mkdir -p "$W"
if [ "$3" != after ]; then $C scan.py list.tsv "$W/out" 0 2 > "$W/log0" & $C scan.py list.tsv "$W/out" 1 2 > "$W/log1"; wait; fi
$C leads.py "$W/out" > leads.txt      # leads.tsv: one row per soundtrack
$C hard.py "$W/out" > hard.txt
$C classes.py "$W/out" > classes.txt
$C refit.py "$W/out" > refit.txt      # refit.tsv: one row per event
$C moved.py > moved.txt
$C steady.py "$W/out" > steady.txt   # steady lines, fitted again
$C voicelike.py $'sources/web-finds/tomasf.se/20250820222836_BRINE0.wav' 28 14 S $'sources/web-finds/tomasf.se/20250820222836_BRINE0.wav' 100 12 S $'sources/web-finds/tomasf.se/20250820222836_BRINE0.wav' 129 12 S \
  "brine/BRINE 2-8IFXh_87c4o.webm" 102 12 S "brine/BRINE 3--q9aFyZcgJ0.webm" 126 12 S "brine/BRINE 7-SbhVt0VKPvM.webm" 81 12 S "brine/BRINE 8-dM17sYXXLos.webm" 96 12 S "brine/BRINE 9-rLtAuguFtAA.webm" 168 12 S \
  "archive-org/unfavorablesemicircle_201912/youtube2/♐DUAL 0-cmcweRQdj1w.webm" 600 60 L > voicelike.txt    # a test that failed
B=(); for i in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 15; do B+=("brine/$(cd ../../brine; ls | grep "^BRINE $i-")"); done; $C sheet.py brine-remainders.png 1500 50 "${B[@]}"
$C clips.py "$W"
