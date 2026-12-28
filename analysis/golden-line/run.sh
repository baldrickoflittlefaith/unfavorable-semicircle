#!/bin/sh
# run.sh PY PICTURE_2022.png LISTFILE : from the project folder, about 8 minutes. PY: python with numpy, scipy and Pillow. Written afterwards; each command was run singly.
# LISTFILE is written here: the installed plain typefaces. Marks, misses and additions: CHECKS.txt
D=analysis/golden-line; export OMP_NUM_THREADS=1; PY="nice $1 -B"
export FREETYPE_PROPERTIES=truetype:interpreter-version=40
LIMITS=first $PY $D/main.py golden > $D/golden-first-40.txt; mv $D/scores-40.tsv $D/scores-first-40.tsv
$PY $D/main.py golden > $D/golden-40.txt; $PY $D/main.py harvest > $D/harvest.txt
FREETYPE_PROPERTIES=truetype:interpreter-version=35 $PY $D/main.py harvest >> $D/harvest.txt
unset FREETYPE_PROPERTIES
for s in ways ways2 java ways3 frozen read verdana heldout harvest_forms; do $PY $D/$s.py > $D/$s.txt; done
fc-list : file | tr -d ':' | sed 's/ *$//' | grep -iE '\.(ttf|otf)$' | grep -viE 'italic|oblique|symbol|emoji|math|music|braille|NotoS(ans|erif)[A-Z][A-Za-z]+-|awesome|icon' | sort -u > $3
$PY $D/rest.py $2 $3 > $D/rest.txt; $PY $D/figure.py
