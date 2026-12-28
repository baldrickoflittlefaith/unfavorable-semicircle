#!/bin/sh
# From the project folder: sh analysis/cullet-parts/run.sh OLD CAGES.json EDGES.json CAGE.pkl WORK     (put together afterwards; not run from start to end; about 35 minutes)
# CAGES.json and EDGES.json are kept in this folder as cages.json and edges.json. drum.json.gz is the output of drum.py, for lead_check.py.
# OLD: folder with snap/ (Blender 2.79b, see analysis/dual-faces). CAGES.json, EDGES.json: made by analysis/cullet-blender (cages.py, hash.py). CAGE.pkl: made by analysis/cullet-shape/mesh.py. WORK: empty folder, full paths.
O=$1; W=$5; cp "$2" "$W/cages.json"; cp "$3" "$W/edges.json"; K=$4; cd analysis/cullet-parts || exit 1; PY="nice python3 -B"; B() { sh old.sh "$O" "$W" "$1"; }; C=$W/cages.json
B prims.py; B look_sub.py; B drum.py; $PY match.py $C $W/drum.json 28 > drum.txt
B box.py; B box2.py; B rod3.py; B rod4.py; B rod5.py; for x in rod rod2 rod3 rod4 rod5; do $PY many.py $C $W/$x.json 30:1:1; done > rod.txt
B box4.py; B box5.py; { for x in open open2; do $PY many.py $C $W/$x.json 33:2; done; for x in open4 open5; do $PY box4_match.py $C $W/$x.json; done; } > open.txt
$PY targets.py $C $W/targets.json; echo 520 > $W/limit.txt; B search2.py > search2.txt; echo 540 > $W/limit.txt; B search3.py > search3.txt
B sleeve.py; $PY sleeve_edges.py; B sleeve_given.py; B sleeve2.py > sleeve2.txt; for x in sleeve sleeve_given sleeve_control; do $PY sleeve_match.py $C $W/$x.json 2; done > sleeve.txt
B hollow.py; $PY hollow_match.py $C $W/hollow.json > hollow.txt; $PY plate.py $C > plate.txt
$PY blocks_start.py $C $W/edges.json $W/blocks_start.json; B blocks.py; $PY blocks_match.py $W/blocks_start.json $W/blocks.json > blocks.txt
$PY -c 'import json,sys; from match import *; json.dump({k: [name(t), name(flip(t))] for k, t in (("drum", target(28)), ("rod", target(30, 1, 1)), ("open", target(33, 2)))}, open(sys.argv[2] + "/want.json", "w"))' $C $W
B models.py; nice ${VENV:-python3} -B figure.py $C $W/models.json "$K"
