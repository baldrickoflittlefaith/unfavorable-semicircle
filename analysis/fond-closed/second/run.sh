#!/bin/sh
# Questions 2 to 4 with the programs of the folder above. Run: sh run.sh WORK PYTHON NAME ...
D=$(dirname "$0"); W=$1; P="nice -n 19 $2 -B -W ignore"; export OMP_NUM_THREADS=1; shift 2
for x in "$@"; do
  [ -s $W/$x/list.npz ] || $P $D/cases.py $W $x
  timeout 200 $P $D/../start.py $W/$x > $W/$x/start.txt 2>&1 || echo "start.py stopped after 200 s; the squares of fond_place.py are the start" >> $W/$x/start.txt
  $P $D/../closed.py $W/$x 0 9 > $W/$x/closed.txt 2>&1
done
