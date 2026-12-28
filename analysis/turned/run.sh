#!/bin/sh
# From the project folder. PY = a Python with numpy, scipy and Pillow. ffmpeg is needed. About 7 minutes.
export OMP_NUM_THREADS=1; D=analysis/turned
nice $PY -B $D/measure.py > $D/measure.txt      # directions of every picture; also directions.tsv
nice $PY -B $D/extra.py > $D/extra.txt          # four small videos added later
nice $PY -B $D/controls.py > $D/controls.txt
nice $PY -B $D/golden.py > $D/golden.txt        # exploring
nice $PY -B $D/explore.py > $D/explore.txt      # exploring, and the levelled pictures
