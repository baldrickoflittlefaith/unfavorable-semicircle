# Everything again, in order. Needs gdal, numpy, scipy, matplotlib, pillow, torch with a graphics card, and about 2 GB in the folder PLACE_WORK.
# About 5 hours with 3 processes. First get the six water files (70W 80W 90W 100W 110W 120W) into PLACE_WORK/jrc:
#   https://storage.googleapis.com/global-surface-water/downloads2021/occurrence/occurrence_80W_60Nv1_4_2021.tif  and so on
# The finished fits-*.tsv are kept: remove them to search again.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; P="nice ${PY:-python3} -B"
$P cells.py > cells.tsv
for i in 0 1 2; do $P search.py 18 250 $i 3 fits-18-$i.tsv > run-18-$i.log 2>&1 & done; wait; $P summary.py 18 > summary-18.txt
for i in 0 1 2 3 4 5; do $P -W ignore check.py $i; done > check.txt
for i in 0 1 2; do $P search_gpu.py 9 18 $i 3 fits-9-$i.tsv > run-9-$i.log 2>&1 & done; wait; $P summary.py 9 > summary-9.txt
$P halves.py > halves.txt; $P refine.py > refine.txt; $P -W ignore land.py > land.txt; $P dates.py > dates.txt; $P -W ignore place.py; $P -W ignore figure.py
