#!/bin/sh
# Everything for the seasons, one after the other. From the project folder: ST_TMP=/an/empty/folder PY=python sh analysis/straighten/run.sh SEASON...
# For each: evidence by width, halves, shuffled copies (scan); layouts by the final rule at the width given by the rule in CHECKS.txt (final.py draw); rows, start, pictures, table; scrambled copies.
set -e
ulimit -v 6000000
d=analysis/straighten
for s in "$@"; do
  nice $PY -B $d/season.py $s scan > $d/season-$s-scan.txt 2>&1
  w=$(sed -n 's/^DRAW \([0-9]*\) .*/\1/p' $d/season-$s-scan.txt | head -1)
  nice $PY -B $d/final.py $s draw $w > $d/season-$s-draw.txt 2>&1
  nice $PY -B $d/pictures.py $s $w > $d/season-$s-rows.txt 2>&1
  nice $PY -B $d/final.py $s scrambled $w > $d/season-$s-scrambled.txt 2>&1
  nice $PY -B $d/halves.py $s > $d/season-$s-halves.txt 2>&1
done
