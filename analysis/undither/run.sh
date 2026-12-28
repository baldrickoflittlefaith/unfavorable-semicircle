#!/bin/sh
# From the project folder: sh analysis/undither/run.sh PY WORK.  PY: a Python with numpy, SciPy, Pillow, numba, PyTorch, scikit-learn, matplotlib. WORK: a temporary folder. About an hour and a half on a busy computer, at most 3 processes
D=analysis/undither; export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P="nice -n 15 $1 -B"
$P $D/panels.py > $D/panels.txt; sh $D/run_choose.sh "$1" "$2"; $P $D/made.py "$2" made > $D/made.txt
sh $D/run_rest.sh "$1" "$2"; sh $D/run_trust.sh "$1" "$2"; $P $D/clip.py > $D/clip.txt; $P $D/parts.py > $D/parts.txt; $P $D/figures.py "$2" > $D/figures.txt; $P $D/smoother.py "$2"
