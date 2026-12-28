# Checks 2 and 3 for CULLET, the real positives and the decoys. Set CM_WORK and PY first.
cd "$(dirname "$0")/../.." || exit 1
D=analysis/cullet-moth
( for t in CULLET STEM DUAL LOCUS HARVEST BERING MOTH20; do nice $PY -B $D/search.py $t MOTH; done
for s in STEM DUAL LOCUS HARVEST; do nice $PY -B $D/search.py CULLET $s; done
for t in CULLET STEM DUAL LOCUS HARVEST MOTH20; do nice $PY -B $D/search.py $t MOTH curved; done ) > $D/search.txt
