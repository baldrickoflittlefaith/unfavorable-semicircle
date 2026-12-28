#!/bin/sh
# Repeats everything here, about two minutes. Needs numpy. Run from the project folder: sh analysis/original-series/parts/run.sh
# Inputs: analysis/videos.csv (colours, characters, file times) and sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv (upload times)
set -e
d=analysis/original-series/parts
for x in breaks restart widths together; do nice python3 -I $d/$x.py > $d/$x.txt; done
nice python3 -I $d/parts.py
nice python3 -I $d/restart_draw.py
