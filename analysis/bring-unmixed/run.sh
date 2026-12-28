#!/bin/sh
# All steps, from the project folder:   PY=python3 sh analysis/bring-unmixed/run.sh   (numpy, scipy, Pillow, ffmpeg with libvpx; about 20 minutes)
export OMP_NUM_THREADS=1; cd "$(dirname "$0")/../.." || exit; D=analysis/bring-unmixed; T=$(mktemp -d)
nice $PY -B $D/colours.py
for s in look lookA mapA whyA typesA combosA maskA undoA orderA tintA thirdA fitA halfB unmix others sqen relock lockmix locknoise; do nice $PY -B $D/$s.py > $D/$s.txt; done
nice $PY -B $D/controls.py "$T" > $D/controls.txt; nice $PY -B $D/all.py
