#!/bin/bash
# bash run.sh PYTHON WORK ORDER : about 45 minutes, one process at a time. ORDER holds edges.npz and fold.npz from analysis/depth-order/run.sh. WORK: an empty folder. Written afterwards; the steps were run one by one.
ulimit -v 6000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ORDER="$3"; cd "$(dirname "$0")"; P() { nice "$Y" -B "$@"; }; Y=$1; W=$2
P joined.py "$W" > joined.txt; for s in joins quiet slide passes; do P $s.py "$W" > $s.txt; done
P cq.py "$W" | grep -v "grid piece" > cq.txt; P pauses3.py "$W" | grep -v "grid piece" > pauses3.txt; P nine.py "$W" | grep -v "grid piece" > nine.txt; P lead4.py "$W" > lead4.txt
P blocks.py > blocks.txt; P phases.py > phases.txt; P clips.py "$W" > clips.txt; P figure.py
# pauses.py and pauses2.py are the two earlier readings of the edges; pauses.txt, pauses2_first.txt and pauses3_first.txt hold a fault described in CHECKS.txt
