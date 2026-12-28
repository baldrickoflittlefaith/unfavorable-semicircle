#!/bin/bash
# bash run.sh WORK PYTHON : WORK is an empty folder with 15 GB free, PYTHON has numpy, scipy and matplotlib. Put together afterwards; not run from start to finish.
# Not included: LOCK.m4v (40 MB) comes from web.archive.org/web/20211129190529id_/http://tomasf.se/projects/semi/videos/LOCK.m4v and goes to WORK/LOCK.m4v.
set -e; cd "$(dirname "$0")"; W=$1; V=$2; A=../../archive-org; ulimit -v 6000000; export OMP_NUM_THREADS=1
RAR="$A/unfavorable-semicircle-archive/Unfavorable Semicircle Archive.rar"; mkdir -p "$W/rar" "$W/two/y" "$W/two/r" "$W/brine"
7z x -y "$RAR" "-o$W/rar" "Unfavorable Semicircle Archive/Second YouTube/*" "Unfavorable Semicircle Archive/Stabilitory Newing/*" > /dev/null
7z x -y "$RAR" "-o$W/two/r" -r '*198571-*' '*606318-*' '*♐ BRILL 500??.mp4' > /dev/null; 7z x -y "$A/unfavorablesemicircle_201912/youtube1.7z" "-o$W/two/y" -r '*198571-*' '*606318-*' > /dev/null
ln -sfn "rar/Unfavorable Semicircle Archive" "$W/packed"; P="$W/packed"
# held.tsv and packed.tsv come from probe.py, groups.tsv from groups.py (see the first lines of both)
nice "$V" -B sound.py "$P" sound.tsv pairs.tsv 2> sound-silent.txt; python3 verdict.py > verdict.tsv
nice "$V" -B brine.py "$P" "$W/brine" > brine.txt; nice "$V" -B cross.py "$P" > cross.txt; nice "$V" -B repeats.py "$P" > repeats.txt
nice "$V" -B picture.py "$P" picture.tsv; python3 picverdict.py > picture-verdict.tsv
nice "$V" -B small.py "$W/two" > small.txt; nice "$V" -B rapid.py "$P" > rapid.txt; nice "$V" -B slim.py "$P" > slim.txt; python3 singles.py > singles.tsv
[ -f "$W/LOCK.m4v" ] && nice "$V" -B lock.py "$W/LOCK.m4v" > lock.txt
nice "$V" -B figure.py "$W/brine" brine-side-by-side.png; nice "$V" -B looks.py "$P" first-looks.png
