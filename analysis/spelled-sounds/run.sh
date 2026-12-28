#!/bin/bash
# bash analysis/spelled-sounds/run.sh WORK PYTHON TORCHPYTHON DEPTHWORK : the commands in the order used. WORK: an empty folder. PYTHON needs numpy, scipy, Pillow; TORCHPYTHON torch, on a graphics card (under 2 GB). DEPTHWORK holds long_clips.npz and long_snd.npz from analysis/depth/run.sh.
# From the project's folder. Written afterwards; not run from start to finish in one go. The full run (all.py) takes about 70 minutes beside other work.
set -e; W=$1; P="nice $2 -B"; T="nice $3 -B"; Z=$4; A=analysis/spelled-sounds; L=analysis/side-difference/list.tsv; export OMP_NUM_THREADS=1; cpu(){ (ulimit -v 6000000; "$@"); }
grep -P '^(7e50c94f|34b564a3|7bcc8dcf|0c134c4e|60df104c)' $L > $W/first.tsv; $T $A/recur.py $W/first.tsv $W/first.out.tsv
for c in 0 1; do for s in .1 .4; do $T $A/within.py 34b564a3 $c 0 715.35 0.5 $s; done; done
cpu $P $A/controls.py $W; $T $A/beat.py $W/ours.tsv $W/ours.beat.tsv; $T $A/recur.py $W/ours.tsv $W/ours.recur.tsv
$T $A/all.py $L $W/recur.tsv $W/beat.tsv
cpu $P $A/newing.py > $A/newing.txt; cpu $P $A/newing_free.py > $A/newing_free.txt
cpu $P $A/depth_order.py $Z/long_clips.npz $Z/long_snd.npz > $A/depth_order.txt; cpu $P $A/depth_far.py $Z/long_clips.npz $Z/long_snd.npz > $A/depth_far.txt; cpu $P $A/depth_1499.py $Z/long_clips.npz $Z/long_snd.npz > $A/depth_1499.txt
$T $A/pieces.py 7e50c94f 0 $W/HOLDOUT.npz; $T $A/pieces.py b6108c0a 0 $W/BR15L.npz; $T $A/pieces.py 5f2db7fb 0 $W/BR45L.npz; $T $A/pieces.py $(grep -F LOCK-P5V $L | cut -f1) 1 $W/LOCKR.npz   # and the other candidates, as printed in pieces.txt
cpu $P $A/order.py $W/HOLDOUT.npz $W/BR15L.npz $W/BR45L.npz $W/LOCKR.npz > $A/order.txt
awk -F'\t' '$2>12' $W/recur.tsv > $W/cand.tsv; $T $A/novel.py $W/cand.tsv $W/novel.tsv   # stopped by hand after the row of LOCUS 11; HOLDOUT, DEPTH, N_ BRILL, PORT, SLIM and FOND were then done singly
$T $A/delays.py 578a2463 0 500 3000   # and the other rows of delays.txt
# recur2.tsv: the 13 mostly silent rows named in CHECKS.txt and HOLDOUT, again: $T $A/all.py $W/again.tsv $W/recur2.tsv $W/beat2.tsv
