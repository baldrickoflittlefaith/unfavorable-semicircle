#!/bin/sh
# Seasons with the frozen method, one after the other. From the project folder: S2_TMP=/an/empty/folder PY=/path/to/python-with-torch-and-numba sh analysis/straighten2/run.sh SEASON:WIDTH...
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
d=analysis/straighten2; w=$d/weights/net.pt
for q in "$@"; do s=${q%:*}; b=${q#*:}
  [ -s $S2_TMP/out/$s-$b.npz ] || nice $PY -B -u $d/season.py $w $s $b layout > $d/season-$s-layout.txt 2>&1
  grep -q "shuffled 5" $d/season-$s-copies.txt 2>/dev/null || nice $PY -B -u $d/season.py $w $s $b copies > $d/season-$s-copies.txt 2>&1
done
