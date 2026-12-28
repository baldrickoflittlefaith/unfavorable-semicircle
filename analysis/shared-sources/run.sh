#!/bin/sh
# Run from the project folder.  sh analysis/shared-sources/run.sh PY PHOTOS1 PHOTOS2 WORK
# PY: a Python with numpy, SciPy, Pillow and PyTorch, and a graphics card (3.8 GB are used). PHOTOS1: skimage/data, PHOTOS2: sklearn/datasets/images (public test pictures). WORK: a temporary folder.
S=analysis/shared-sources; P="nice $1 -B"
$P $S/build.py
$P $S/search_a.py $2 $3 > $S/search_a.txt          # about 80 minutes
$P $S/search_b.py $2 $3 > $S/search_b.txt          # 15 to 35 minutes
SAME=1 $P $S/search_a.py $2 $3 > $S/search_a_same.txt; SAME=1 $P $S/search_b.py $2 $3 > $S/search_b_same.txt
$P $S/corrected.py > $S/corrected.txt
$P $S/second.py $2 $3 > $S/second.txt; $P $S/third.py $2 $3 > $S/third.txt; $P $S/draw.py $2 $3
$P $S/same.py > $S/same.txt; $P $S/figure.py
$P $S/for_speckle.py $4/c.npz; gcc -O3 -shared -fPIC -o $4/hits.so analysis/speckle/hits.c; $P analysis/speckle/pairs.py $4/c.npz $4/hits.so $S/scattered.tsv > $S/scattered.txt
$P $S/planted.py $2 $3 > $S/planted.txt            # reads bars.txt: best control pair of search A and the 99% level
$P $S/bring_broad.py > $S/bring_broad.txt; $P $S/planted_b.py > $S/planted_b.txt
