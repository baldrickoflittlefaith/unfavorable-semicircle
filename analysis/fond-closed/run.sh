#!/bin/sh
# All steps after the repeat of the published programs. Run: sh run.sh WORK PYTHON      WORK holds fond-place.npz and fond-fill.npz from fond_place.py and fond_fill.py
D=$(dirname "$0"); W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1
Q="planted1 planted2 planted3 planted4 planted5 planted6"; C="planted1-cut planted2-cut planted3-cut planted4-cut planted5-cut planted6-cut"
for x in practice1 practice2 practice3 $Q $C; do [ -s $W/$x/list.npz ] || $P $D/lists.py $W $x; [ -s $W/$x/fond-fill.npz ] || $P $D/start.py $W/$x > $W/$x/start.txt; done
$P $D/gate.py $W . $Q $C > $W/gate.txt
for x in $Q; do [ -s $W/$x/run-9.npz ] || $P $D/closed.py $W/$x 0 9 > $W/$x/closed.txt 2>&1; done
$P $D/score.py $W $Q > $W/score-planted.txt 2>&1
# FOND only if all six are recovered
[ "$(grep -o 'found [0-9.]*;' $W/score-planted.txt | awk '$2 >= .9' | wc -l)" = 6 ] || { echo "stopped: a planted object is not recovered" >> $W/score-planted.txt; exit 1; }
for x in fond fond-hidden fond-shuffled; do $P $D/lists.py $W $x; [ $x = fond ] && cp $W/fond-fill.npz $W/fond/ || $P $D/start.py $W/$x > $W/$x/start.txt; $P $D/closed.py $W/$x 0 9 > $W/$x/closed.txt 2>&1; done
$P $D/score.py $W fond fond-hidden fond-shuffled > $W/score-fond.txt 2>&1
