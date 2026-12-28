#!/bin/sh
# Repeats every test. Run in this folder: sh run.sh TMP [HEADS]
# TMP = any empty folder outside the project; HEADS = folder with the genuine files (fetch.sh makes it). Without HEADS the three tests that need them are skipped.
T=$1; H=$2; N=../inputs/noise.pkl
gcc -O2 -shared -fPIC jdec.c -o $T/jdec.so -lm || exit 1
python3 formats.py $N > formats.txt
python3 same_file.py $N ../../../sources/community-wiki/docs/Wikipedia_art_screencap.jpg > same_file.txt
python3 planes.py $N > planes.txt
python3 hdr.py $N > hdr.txt
: > jdc.txt
for c in "caf5ccfe 5978 6162" "d7eb3980 6005 6189" "06c77a84 6147 6331"; do set -- $c
  echo "== $1" >> jdc.txt; python3 jdc.py $N $T/jdec.so $1 jpeg/$1 $2 $3 >> jdc.txt; python3 jview.py jpeg/$1 $T/$1.png >> jdc.txt; done
python3 sheet.py
[ -n "$H" ] && { python3 gsm.py $N $H gsm_frames.json > gsm.txt; python3 direct.py $N $H genuine-files.tsv > direct.txt; python3 -I imps.py $H imports_stats.pkl; }
FIR=fir/fir_fa8ce465.npy END=4592 python3 names_end.py fa8ce465 4592 0:5 13 $N > names_fa8ce465.txt
: > imports_controls.txt
for c in "fa8ce465 names_fa8ce465.txt 4592 47" "d66ea459 ../ue4/names_d66ea459.txt 1859 24" "8f9439bb ../ue4/names_8f9439bb.txt 8217 108"; do set -- $c
  python3 imports.py $N $1 $2 imports_stats.pkl $3 $4 > imports_$1.txt
  for s in 1 2 3; do echo "$1 records shuffled, seed $s: $(CTRL=$s python3 imports.py $N $1 $2 imports_stats.pkl $3 $4 | tail -2 | tr '\n' ' ')" >> imports_controls.txt; done; done
