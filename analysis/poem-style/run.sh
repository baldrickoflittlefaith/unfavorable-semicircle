#!/bin/sh
# Everything in order, one process at a time. Arguments: a Python with numpy, scipy, sklearn and torch; the folder of books (NUMBER/NUMBER.txt, list in books.txt); a working folder.
PY=$1; export POEM_BOOKS=$2 POEM_OUT=$3 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd "$(dirname "$0")" || exit 1
for w in A B; do [ -f "$3/net_$w.json" ] || nice "$PY" -B letter_net.py $w 24 > letter_net_$w.txt; done
for p in reference generate known_texts measure errors author structure; do nice "$PY" -B $p.py > $p.txt || exit 1; done
