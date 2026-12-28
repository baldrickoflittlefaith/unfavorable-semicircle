#!/bin/sh
# All steps, in order, from the project folder: sh analysis/frame-rate/run.sh TMPDIR (needs about 3 GB there). Put together afterwards; not run from start to end in one piece.
ulimit -v 6000000; export OMP_NUM_THREADS=1; P="nice python3 -B"; A=analysis/frame-rate
$P $A/list.py; $P $A/control.py "$1"; sh $A/run_frames.sh "$1/out"
for s in judge rates slip size moth moth_square draw; do $P $A/$s.py "$1/out"; done
$P $A/second_check.py
# The comparison table, after the change in facts.tsv
for s in make table draw; do $P analysis/compared-page/$s.py; done; $P analysis/compared-page/count.py > analysis/compared-page/count.txt
