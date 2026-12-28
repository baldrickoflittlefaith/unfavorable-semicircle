#!/bin/bash
# All steps, about 15 minutes with two processes.   WORK=SCRATCHFOLDER bash run.sh PYTHON BUCKEYEFOLDER    PYTHON: numpy, scipy, matplotlib. Needs espeak-ng and ffmpeg.   Put together from the steps as run; not run from start to finish.
set -e; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P() { nice -n 19 "$Y" -B "$@"; }; Y=$1
P tokens.py "$2" s03 s06 s10 s11 s13 s15 s19 s22 s23 s24 s28 s29 s30 s32 s33 s34 s35 s36 s38 s40 > tokens.txt
P gate.py 0 2 > "$WORK/gate-0.tsv" & P gate.py 1 2 > "$WORK/gate-1.tsv"; wait
(printf 'kind\tseed\tvoice\twords\tright_distance\twords_missed\tscore\tdistance\tline_99\thalf1\thalf1_line\thalf2\thalf2_line\tat_double\twithout_level_pitch\twithout_line\n'; sort -k1,1 -k2,2n "$WORK"/gate-[01].tsv) > gate.tsv
P gate_sum.py gate.tsv > gate.txt; P depth.py > depth.txt; P reach.py > reach.txt; P draw.py
