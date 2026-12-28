#!/bin/bash
# run.sh PYTHON EMPTYFOLDER : every step, in order, from this folder. PYTHON needs torch with a graphics card (under 2 GB), scipy, matplotlib. About 25 minutes.
# The steps were run one at a time; this script was written afterwards and has not been run from start to finish. The card's driver refuses to start under a limit of address space, so none is set.
set -e; PY=$1; T=$2; test ! -e rates.jsonl || { echo "rates.jsonl exists"; exit 1; }
nice $PY -B rates.py analysis/side-difference/list.tsv rates.jsonl
python3 judge.py rates.jsonl table.tsv > judge.txt; python3 known.py rates.jsonl > known.txt; nice $PY -B reach.py $T > reach.txt
while IFS='|' read -r n s c r t; do nice $PY -B track.py "$n" $s $c $r $t < /dev/null | tail -1; done < drift_list.txt > drift.txt
nice $PY -B controls.py $T > controls.txt
nice $PY -B values.py HULL L 1829.76 2 6 "BROAD 0" one 4419.20 95 30 "BROAD 0" one 4419.20 1584 30 "LOCUS 2-" one 360 1000 60 HARVEST- one 5000 1000 30 JALV one 933.5705 1000 60 LONE one 2588 5 60 BERING L 5512 180 60 PER- one 9669.334 0 15 LOYAL one 7285.675 300 30 "DUAL 0" L 5000 200 30 DIAGONAL one 802.161 10 100 > values.txt
nice $PY -B tone.py LONE one d2 2588 JALV one d2 933.5705 BERING L w4 5512 PER- one w4 9669.334 LOYAL one w4 7285.675 HULL L d2 1829.76 "BROAD 0" one d2 4419.20 "DUAL 0" L d2 5000 HARVEST- one d2 5000 > tone.txt
nice $PY -B parts.py LONE one d2 2588 1 LONE one d2 2588 5 LONE one d2 2588 20 DIAGONAL one d2 802.2 3 "DUAL 0" L d2 5000 5 PER- one w4 9669.334 5 BERING L w4 5512 5 LOYAL one w4 7285.675 5 JALV one d2 933.5705 5 HULL L d2 1829.76 5 > parts.txt
nice $PY -B lone.py LONE one 2588 5 62 > lone.txt; nice $PY -B mirror.py $T > mirror.txt; nice $PY -B lone2.py $T > lone2.txt
nice $PY -B edge.py "DUAL 0" L 5000 60 60 "DUAL 0" L 5000 1500 60 BERING L 5512 60 60 BERING L 5512 400 60 PER- one 9669.334 0 15 LOYAL one 7285.675 300 60 LOYAL one 7285.675 1500 60 JALV one 933.5705 1000 60 HULL L 1829.76 2 6 "BROAD 0" one 4419.2 1584 30 "BRINE 5" L 5000 10 100 "FEND 12" one 100 100 200 "LOCUS 2-" one 360 1000 100 DIAGONAL one 802.2 20 150 SQEN.mp4 one 11087.55 0 50 > edge.txt
nice $PY -B dual.py > dual.txt; nice $PY -B dual2.py > dual2.txt; nice $PY -B tone_mono.py > tone_mono.txt
python3 final.py table.tsv final.tsv > final.txt; nice $PY -B figure.py steady-rates.png
