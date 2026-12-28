#!/bin/sh
# From the project folder: sh analysis/cullet-blender/run.sh SHAPEWORK WORK   (about 25 minutes)
# SHAPEWORK: the work folder of analysis/cullet-shape/run.sh (cage.pkl, smooth.pkl).  WORK/env/v must hold Blender:
#   uv venv --python 3.11 WORK/env/v && uv pip install --no-cache --only-binary :all: --python WORK/env/v/bin/python bpy==4.2.23
S=$1; W=$2; cd analysis/cullet-blender || exit 1; PY=${PY:-python3}; B="nice $W/env/v/bin/python -B"; J=$W/work; mkdir -p $J/user results; export BLENDER_USER_RESOURCES=$J/user TMPDIR=$J
$PY -B cages.py $S $J/cages.json; $PY -B look.py $J/cages.json > results/look.txt
$B inside.py > results/inside.txt; $B build.py $J/built.json; $PY -B compare.py $J/cages.json $J/built.json > results/compare.txt
$B extrude.py $J/extrude.json; $PY -B hash.py $J/cages.json $J/extrude.json > results/hash.txt
$B replay.py $J/cages.json $J/edges.json 6000 > results/replay.txt; $B replay.py $J/cages.json $J/edges.json 1000 plain > results/replay-control.txt
$B search.py $J/cages.json 100 > results/search.txt; sh noise.sh $S $W
[ -f $J/replayed.json ] && $PY -B figure.py $J/cages.json $J/extrude.json $J/replayed.json
