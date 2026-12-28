#!/bin/sh
# All steps, from the project folder:   PY=python3 sh analysis/brill-small/run.sh WORKFOLDER   (numpy, scipy, Pillow, matplotlib, ffmpeg; about eight minutes, 2 GB of memory, 1 GB in WORKFOLDER)
export OMP_NUM_THREADS=1; cd "$(dirname "$0")/../.." || exit; D=analysis/brill-small; W=$1; mkdir -p "$W"
nice $PY -B $D/controls.py "$W"; cp "$W/c-key.tsv" $D/controls-key.tsv; nice $PY -B $D/bank.py "$W"
nice $PY -B $D/size.py "$W" "$W"/c*.jpg > $D/controls-size.txt; nice $PY -B $D/judge.py > $D/judge.txt
{ nice $PY -B $D/size.py "$W" sources/community-wiki/docs/june_22_brill_composite.jpg; nice $PY -B $D/size.py "$W"; } > $D/brill-size.txt
for s in fold codecs codecs2 recover; do nice $PY -B $D/$s.py > $D/$s.txt; done
nice $PY -B $D/finish.py "$W" > $D/finish.txt; nice $PY -B $D/again.py > $D/again.txt
nice $PY -B $D/others.py > $D/others.tsv; nice $PY -B $D/others.py first > $D/others-first-rule.tsv; nice $PY -B $D/figure.py
