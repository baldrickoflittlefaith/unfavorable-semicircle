#!/bin/sh
# sh analysis/clip-colours/run.sh WORK PYTHON   from the project folder. WORK: empty folder, 0.7 GB, about 85 minutes. Put together afterwards; the steps were run one by one, and this file has not been run from start to end.
set -e; D=analysis/clip-colours; W=$1; P=$2; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; py() { f=$1; shift; nice "$P" -B $D/$f.py "$@"; }
py lists "$W"; py made "$W"; py measure "$W/made.tsv" "$W/made.npz"; py measure "$W/sample.tsv" "$W/sample.npz"
py judge "$W/made.npz" "$W/made.npz" > $D/made.txt; py judge "$W/sample.npz" "$W/made.npz" > $D/sample.txt
py depth "$W/depth.npz"; py judge "$W/depth.npz" "$W/made.npz" > $D/depth.txt
split -d -n l/6 "$W/all.tsv" "$W/part"; A=; for i in 00 01 02 03 04 05; do py measure "$W/part$i" "$W/all$i.npz"; A="$A${A:+,}$W/all$i.npz"; done
py judge "$A" "$W/made.npz" each > $D/all.txt; py made_one "$W" > $D/made_one.txt; py small "$W" > $D/small.txt; py lead_check "$W/sample.tsv" > $D/lead_check.txt; py join "$W" > $D/join.txt; py figure "$W"
# singles.txt: the same two programs on a list of 15 short single videos and re-uploads, BRILL B and OR_101
