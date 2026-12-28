#!/bin/bash
# Everything behind the CRIMP question. bash analysis/brother-crimp/run.sh EMPTYFOLDER PYTHON     (numpy, scipy, matplotlib, torch with a graphics card; ffmpeg, rubberband, soundstretch). About 4 hours.
# Written afterwards from the commands that were run one by one. It has not been run from start to finish.
export WORK=$1; PY="nice $2 -B"; cd "$(dirname "$0")"
NEO="../../archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NEO.mp4"
$PY known.py > known_wave.txt; $PY known_outline.py "$NEO" > known_outline.txt
$PY wave.py "SNB 2" CRIMP 0.125 64; $PY judge.py "SNB 2" CRIMP > judge_brother2_crimp.txt; $PY judge.py "SNB 2" CRIMP late > judge_brother2_crimp_late.txt; $PY buzz.py > buzz.txt
for a in HULL+UPRIGHT+FOLD LANYARD RAPID LONE; do $PY wave.py "SNB 2" $a 1 64 late; $PY judge.py "SNB 2" $a late > judge_brother2_$a.txt; done
for n in 0 1 12 13 15 16 18 32 45 48; do $PY wave.py "SNB $n" CRIMP 1 64 every=2; $PY judge.py "SNB $n" CRIMP > judge_sn_brother${n}_crimp.txt; done
$PY wave.py "BRO 2" CRIMP 1 64 every=8; $PY judge.py "BRO 2" CRIMP > judge_second_channel_brother2_crimp.txt
for a in CRIMP HULL+UPRIGHT+FOLD RAPID; do $PY outline.py "SNB 2" $a 1 64 140 180; done > outline_brother2.txt
$PY limits.py wave > limits_wave.txt; $PY limits.py outline > limits_outline.txt
$PY follow_hits.py > follow_hits.txt; $PY figure.py; cd ../..; $PY analysis/brother-crimp/lead_check.py > analysis/brother-crimp/lead_check.txt
