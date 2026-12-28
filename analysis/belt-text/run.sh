#!/bin/sh
# run.sh WORK SNWORK SCRATCH PYTHON : the commands in their order. Written afterwards; not run from start to finish.
# WORK: empty folder. SNWORK: the folder of analysis/sn-clock/run.sh (BE/values.pkl, RATE/values.pkl). SCRATCH: folder with the public programs and Unreal packages.
W=$1; export OMP_NUM_THREADS=1; P="nice $4 -B"; cd "$(dirname "$0")"
$P choose.py $W $2 > choose.txt; $P groups.py $W > groups.txt; $P join.py $W > join.txt; $P error.py $W 122 > error.txt
$P ours.py $W $3 > ours.txt; $P scale.py $W > scale.txt
$P words.py $W real > words-real.txt; $P words.py $W real back > words-back.txt; $P words.py $W own "text of programs" > words-own.txt
WORDS=words2.txt $P words.py $W real > words2-real.txt; WORDS=words2.txt $P words.py $W real back > words2-back.txt
D="$3/brother-texture $3/ue4 $3/unreal-work $3/belt-unreal $3/hull-blueprint $3/program-files"
nice python3 -I packages.py $D > packages.txt; $P runs.py $W > runs.txt; $P prefix.py $W > prefix.txt; $P gaps.py $W > gaps.txt; $P table68.py $W > table68.txt
$P table.py $W > table.txt; $P whole.py $W K2Node_CallFunction EdGraphSchema_K2 K2Node_IfThenElse EdGraphNode_Comment DefaultValue > whole.txt
nice python3 -I fib.py $D > fib.txt; $P manager.py $W > manager.txt; $P why22.py $W > why22.txt; $P where.py $W > where.txt
