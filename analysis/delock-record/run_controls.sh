#!/bin/sh
# run_controls.sh PYTHON SOUNDS WORK KIND(D|R): the made examples and their controls, one process
PY=$1; SND=$2; W=$3; K=$4; A=$(dirname "$0"); export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
R="r1 r2 r3 r4 r5 r6 r7 r8 r9 r10 r11 r12 r13 r14 r15 r16"
for g in 1 2 3; do nice -n 19 $PY -W ignore -B $A/made.py $SND $W $K $g $R h2 h3 h4 2>/dev/null; done > $A/made-$K.txt
go() { nice -n 19 $PY -B $A/controls.py $SND $W $K "$@" >> $A/controls-$K.tsv; }
printf 'type\tstrength\tvideo\trecord\tlength\tpitch\tstart\tcoarse\tpieces\thits\tscatter\tlike\tmargin\tonset\tonset_displaced\ttime\n' > $A/controls-$K.tsv
go 1 h2:h3 h2:h4 h3:h2 h3:h4 h4:h2 h4:h3
go 3 h2:h2 h3:h3 h4:h4
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16; do go 3 r$i:r$i; done
for i in 1 2 3 4 5 6 7 8; do go 2 r$i:r$i; go 1 r$i:r$i-; done
go 2 h2:h2; go 2 h3:h3
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do go 1 r$i:r$((i+4)); done
