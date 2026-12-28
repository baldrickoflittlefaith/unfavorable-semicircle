#!/bin/sh
# sh analysis/sharpened/run.sh PYTHON PHOTO_FOLDER...   from the project folder. The folders hold the free photographs of scikit-image (skimage/data), scikit-learn (datasets/images) and matplotlib (sample_data).
# Written afterwards; the steps were run one by one. About an hour. undo-first-run, -second-run and -third-run.txt are from earlier forms of undo.py (see CHECKS.txt).
PY=$1; shift; D=analysis/sharpened
for s in measure falserate stripes relatives patterns classify quarters restore fond undo loyal_blur; do nice "$PY" -B $D/$s.py "$@" > $D/$s.txt; done
nice "$PY" -B $D/figure.py "$@"
