#!/bin/sh
# run.sh BROAD.npy FILES WORK TORCH : from the project folder. Written afterwards; the steps were run one by one, not this file from start to finish.
# BROAD.npy: see analysis/hull-broad-bytes. FILES: folder with the 189 files (unpack.py of analysis/broad-program). WORK: empty folder. TORCH: python with torch, scipy, matplotlib.
N=$1; F=$2; W=$3; P="nice $4 -B"; D=analysis/broad-rest
$P $D/subtract.py $N $F analysis/broad-program/cover.tsv $W/subtract.tsv > $D/subtract.txt
awk 'NR%20==5' $W/subtract.tsv > $W/few.tsv; $P $D/second.py $N $F $W/few.tsv $W/few2.tsv          # a second file on the same clock
$P $D/loop.py $N > $D/loop.txt
$P $D/spectra.py $N $W/list.txt > $D/spectra.txt                                                   # list.txt: 1,221 sound files, one a line
{ $P $D/hp.py $N $F $W/hp.tsv; $P $D/hp.py $N $F $W/hpb.tsv back; $P $D/hp.py $N $F $W/hps.tsv n=1024 lim=.35; $P $D/hp.py $N $F $W/hpsb.tsv n=1024 lim=.35 back; } > $D/hp.txt
python3 -I $D/hplines.py $W/hp.tsv > $D/hplines.txt
$P $D/joint.py $N $F $W/hp.tsv x made > $D/joint-made.txt; $P $D/joint.py $N $F $W/hp.tsv $W/joint.npz step=4 > $D/joint.txt
$P $D/remainder.py $N $F $W/hp.tsv $W/hps.tsv $W/rest.npz
$P $D/coherence.py $W/rest.npz > $D/coherence.txt
{ $P $D/rate.py $W/rest.npz $F made lo=994 hi=1000; $P $D/rate.py $W/rest.npz $F lo=800 hi=1300; $P $D/rate.py $W/rest.npz $F back lo=800 hi=1300; $P $D/rate.py $W/rest.npz $F lo=1300 hi=2300 step=.5; } > $D/rate.txt
$P $D/gaps.py $N > $D/gaps.txt; for r in 0.5 0.75 1.5 2; do $P $D/hp.py $N $F $W/r.tsv rate=$r n=4096 lim=.2; done > $D/rates-hp.txt
for p in "a 445 465" "b 610.5 630.5" "c 2957 2977" "d 1500 1560" "e 1880 1940" "f 760 820"; do set -- $p; $P $D/remainder.py $N $F $W/hp.tsv $W/hps.tsv $W/wide-$1.npz from=$2 to=$3 cut=760; done
$P $D/passages.py $W $W/rest.npz $N > $D/passages.txt; $P $D/figure.py $W/rest.npz $N $D/separation.png 1530
