#!/bin/sh
# Every video of list.tsv through frames.py, one after another, into the folder given; then 17 of the 54 of MOTH. About 45 minutes. From the project folder: sh analysis/frame-rate/run_frames.sh OUTDIR
ulimit -v 6000000; mkdir -p "$1"; export OMP_NUM_THREADS=1
{ tail -n +2 analysis/frame-rate/list.tsv | grep -v moth-; grep -E 'moth-(0|1|2|5|10|15|20|25|30|35|40|45|47|48|50|54|55)\s' analysis/frame-rate/list.tsv; } | while IFS="$(printf '\t')" read -r name fps codec frames path; do
  out="$1/$(echo "$name" | tr '/ ' '__').$codec.npy"; [ -e "$out" ] || nice python3 -B analysis/frame-rate/frames.py "$path" "$out" < /dev/null
done
