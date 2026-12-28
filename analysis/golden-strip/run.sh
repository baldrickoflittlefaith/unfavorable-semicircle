#!/bin/sh
# Everything in this folder, from the project folder. The searches take about 20 minutes with three processes.
PY="python3 -B"; export OMP_NUM_THREADS=1; D=analysis/golden-strip
for s in panel seam dual rules period fixed; do nice -n15 $PY $D/$s.py > $D/$s.txt; done
for m in real planted; do for i in 0 1 2; do nice -n15 $PY $D/search.py $m $i 3 > /dev/null & done; wait; done
nice -n15 $PY $D/report.py > $D/report.txt; nice -n15 $PY $D/figure.py
