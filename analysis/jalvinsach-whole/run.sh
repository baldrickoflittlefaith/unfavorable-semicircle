#!/bin/sh
# From the project folder: sh analysis/jalvinsach-whole/run.sh PY PHOTOS SAMPLES WORK
# PY: a Python with numpy, SciPy, Pillow, numba, matplotlib. PHOTOS: sklearn/datasets/images. SAMPLES: matplotlib/mpl-data/sample_data (test photographs). WORK: a temporary folder
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; D=analysis/jalvinsach-whole; P="nice $1 -B"
for s in mask content_moves border put_back put_back2 moved unseen layers; do $P $D/$s.py > $D/$s.txt; done
$P $D/compare.py $2 $3 plant > $D/compare_planted.txt; $P $D/compare.py $2 $3 weak > $D/compare_weak.txt; $P $D/compare.py $2 $3 all > $D/compare.txt      # 25 minutes
$P $D/row1.py > $D/row1.txt; $P $D/elsewhere.py > $D/elsewhere.txt
$P -I analysis/speckle/build.py $4/pics.npz > /dev/null
$P $D/elsewhere2.py > $D/elsewhere2.txt
for s in grey dither weave search; do $P $D/old.py $s $4/pics.npz $4/s > $D/old_$s.txt; done
$P $D/figures.py
