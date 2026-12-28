# From the folder analysis/bring-place, one after the other; finished runs are skipped. PY = a Python with torch, scipy and Pillow.
# Before: python tiles.py s2cloudless-2020_3857 12 54.0 -73.2 170 ; python fetch_wide.py ; the JRC files (folder names in search.py and wide.py)
PY="${PY:-python3} -B"; export OMP_NUM_THREADS=1; mkdir -p log
r() { [ -s "log/$1-$2-$3-$5.txt" ] || nice $PY run.py "$@" > "log/$1-$2-$3-$5.txt"; }
r BRING light 10 250 1
r BRING water 10 250 1
r "HARVEST bottom" light 10 25 2
nice $PY wide.py light BRING > log/wide-BRING-light.txt
nice $PY wide.py water BRING > log/wide-BRING-water.txt
r "GOLDEN bottom right" light 10 250 2
r "GOLDEN top left" light 10 250 2
r "HARVEST top left, first" light 10 250 2
r "HARVEST top left, second" light 10 250 2
r JALVINSACH light 10 250 3
r moved1 light 10 250 1
r BRING light 7 9.7 1
