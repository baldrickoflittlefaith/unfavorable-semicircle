#!/bin/sh
# From the project folder: sh analysis/vector-sources/run.sh WORK PYTHON FONTLIST     Put together afterwards; the steps were run one by one.
# WORK: empty folder. PYTHON: numpy, scipy, torch, matplotlib, fontTools. FONTLIST: a text file with the font files of the computer (fc-list : file).
W=$1; P=$2; S=analysis/vector-sources; O=$W/outline.so; gcc -O3 -march=native -shared -fPIC $S/outline.c -o $O -lm; V=$W bash $S/download.sh
mkdir $W/fa; tar -xzf $W/dl/fa/v4.7.0.tar.gz -C $W/fa --wildcards '*.ttf'; find $W/fa -name '*.ttf' > $W/fa.lst
nice $P -B -I $S/fonts.py $W $O fa $W/fa.lst; nice $P -B -I $S/fonts.py $W $O installed-fonts $3
nice $P -B -I $S/library.py $W $O tango gameicons gnome gnomex adwaita breeze oxygen flags twemoji emojione noto ocal018 ocal17 ocal14 ocal06 ocal12 ocal02
for x in kind search second deeper; do nice $P -B -W ignore $S/$x.py $W $O > $W/$x.txt; done; nice $P -B -W ignore $S/figure.py $W $O
