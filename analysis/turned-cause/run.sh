#!/bin/sh
# All steps, from the project folder:   PY=python3 sh analysis/turned-cause/run.sh   (numpy, scipy, Pillow, scikit-learn, matplotlib, ffmpeg with libvpx, ImageMagick 7)
export OMP_NUM_THREADS=1 MAGICK_THREAD_LIMIT=1; cd "$(dirname "$0")/../.." || exit; D=analysis/turned-cause; T=$(mktemp -d)
nice $PY -B $D/frames.py; nice $PY -B $D/maps.py
for s in lock1 lock2 lock3 lost fake levels mask1 decode grey1 tints predict zones stages older lockmodel setback; do nice $PY -B $D/$s.py > $D/$s.txt; done
for s in ops steps tools; do nice $PY -B $D/$s.py "$T" > $D/$s.txt; done
