#!/bin/bash
# bash run_sound.sh PYTHON PACKEDFOLDER : every video of groups.tsv, about an hour
ulimit -v 6000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd "$(dirname "$0")"
nice "$1" -B sound.py "$2" sound.tsv pairs.tsv 2> sound-silent.txt
