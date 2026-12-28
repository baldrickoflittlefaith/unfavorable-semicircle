#!/bin/bash
# The commands in their order. Written afterwards; not run from start to finish.
# bash run.sh WORK HEADS TREES NOISES HULL.npy PYTHON TORCHPYTHON
# HEADS: first 90 kB of public packages; TREES: file lists of public projects; NOISES: season 15's noises (see analysis/season15 and analysis/table-rows)
# Marks and changes: CHECKS.txt. The first run of reach.py used tables of one constant size as well and is kept as reach-first.txt.
set -e; cd "$(dirname "$0")"; export BELTWORK=$1; W=$1; H=$2; P="nice $6 -u -B"; mkdir -p "$W"
sed 's/hits\[:12\]/hits/' ../table-rows/unreal_scan.py > "$W/scan_all.py"          # all hits of the rule, not only 12 a video; its output is hits.txt
python3 -I exports.py "$W/exports.pkl" "$H"
$P classes.py "$H" "$W/classes.pkl"
$P batch.py hits.txt "$W/pieces2"
$P read.py "BELT 20.mp4" L 274.46 141 5.2625 - "$W/r20.npz"
$P table.py "$W/r20.npz" belt-20-table.tsv > table.txt
$P whole.py "$W/exports.pkl" belt-20-table.tsv > whole.txt
$P kind.py "$W/classes.pkl" "$W/r20.npz:1:105"
$P overlap2.py "$W/pieces2" > overlap2.txt
$P join.py "$W/pieces2" "$W/joins" "$W/classes.pkl" > join.txt
$P fingerprint.py "$W/exports.pkl" "$W/joins" > fingerprint.txt
$P version.py "$W/classes.pkl" K2Node_CallFunction "$W/r20.npz:1:105" > version_calls.txt
$P kind.py "$W/classes.pkl" $(ls "$W"/joins/join_19_41*.npz):20:200 > kind.txt
$P version.py "$W/classes.pkl" EdGraphPin $(ls "$W"/joins/join_19_41*.npz):20:200 $(ls "$W"/joins/join_19_17*.npz):0:120 > version_joints.txt
python3 -I outside.py "$3" "$H" "$W/sizes"
python3 -I fetch.py "$W/sizes/kinds.json" "$W/dl" "$W/downloads-files.tsv"
$P figure.py "$W/r20.npz" belt-20-table.tsv "$W/classes.pkl" belt-20-bytes.png
$P reach.py "$H" "$W/ours" > reach.txt
$P pos_why.py "$H" "$W/ours" > pos_why.txt
nice "$7" -u -B search.py "$4" "$5" > search.txt
