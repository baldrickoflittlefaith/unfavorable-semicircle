#!/bin/sh
# All steps, from the project folder:   PY=python3 sh analysis/copied-parts/run.sh   (numpy, scipy, Pillow, torch, ffmpeg; about 1.3 GB of graphics memory; several hours on a shared card)
# main.tsv, whole.tsv, every.tsv, across.tsv and woven.txt are added to: remove them first.
export OMP_NUM_THREADS=1; cd "$(dirname "$0")/../.." || exit; D=analysis/copied-parts
FIRST='BROTHER|GOLDEN top left, first|GOLDEN top left, second|GOLDEN top right, first|GOLDEN top right, second|GOLDEN bottom left, first|GOLDEN bottom left, second|GOLDEN bottom right, first|GOLDEN bottom right, second'
MORE='GOLDEN strip, first|GOLDEN strip, second|LOYAL|LOCK|BRING|HARVEST top left, first|HARVEST top left, second|HARVEST top right|HARVEST bottom|RAPID|CLEAN'
REST='FEND chart 3|FOND bands|FOND lines|DELOCK still|CFO|JALVINSACH, rows moved back|SECOND|Season 4, one layout|Season 5, one layout|Season 7b, one layout|Season 16, one layout|Season 17, one layout|NODE|PORT|RUN|BROAD|BRILL'
each() { s=$1; IFS='|'; set -- $2; unset IFS; nice $PY -B $D/$s "$@"; }
each main.py "$FIRST|$MORE|$REST"
nice $PY -B $D/woven.py 32 2 "HARVEST top left" "GOLDEN top left" "GOLDEN top right" "GOLDEN bottom left" "GOLDEN bottom right" "GOLDEN strip"
each whole.py "$FIRST|$MORE|$REST|BRING, 3 pixels left out"
each every.py "BROTHER|HARVEST top left, second"   # dropped after two pictures: the control failed
each limits.py "$FIRST|$MORE|$REST"; each sharp.py "$FIRST|$MORE|$REST"
nice $PY -B $D/across.py
for s in bring bring2 loyal rapid clean golden jalvinsach harvest broad table; do nice $PY -B $D/$s.py; done
