#!/bin/sh
# sh run.sh SCRATCH PYTHON RELOCK.webm PROGRAM CORPUS LIST   (SCRATCH holds relock-inside/kept.npy; PROGRAM: a held 32-bit program; CORPUS: files joined, without .bin; LIST: start, size). Written after the work; not run from start to finish.
export SCRATCH=$1 OMP_NUM_THREADS=1; W=$1/relock-file; P="nice -n 15 $2 -B"; mkdir -p $W; cd "$(dirname "$0")"
$P rate.py $3 > rate.txt; $P filter.py; $P selfmap.py > selfmap.txt
$P plateaus.py plat.npy "((8,46,231.23),(543,633,556.5045))"; $P plateaus.py plat2.npy "((46,78,231.18),)"; $P unit.py > unit.txt
$P sections.py > sections.txt; $P figures.py; $P dos.py > dos.txt; $P long.py > long.txt; $P rows768.py 597 617 > rows768.txt
for r in u8 mono q16; do $P control.py $4 1500000 $r $r; done; $P pictures.py > pictures.txt      # pictures.py and long.py also need: control.py HEARTHSTONE 10900000 icon u8
$P pieces.py $W/pc.npy 240 4 "((47,78),)" plat2.npy; $P pieces.py $W/pr.npy 240 2 "((26,46),)" plat.npy      # p4.npy: pieces 1, 2 and 4 of the first file, piece 2 of the second
$P -I seek4.py $5 $W/hits.tsv $W/p4.npy 0/1 $6
