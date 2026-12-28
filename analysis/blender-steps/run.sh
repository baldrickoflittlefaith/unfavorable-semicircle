#!/bin/sh
# sh analysis/blender-steps/run.sh WORK OLD REMESH_WORK PYTHON   from the project folder. Put together afterwards; the steps were run one by one. WORK: empty folder. OLD: folder with Blender 2.79b in snap/. REMESH_WORK: work folder of analysis/remesh-order.
set -e; D=analysis/blender-steps; W=$1; O=$2; R=$3; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; old() { sh $D/old.sh "$O" "$W" "$1" 2>&1 | grep RESULT; }; py() { f=$1; shift; nice "$P" -B $D/$f.py "$@"; }; P=$4
py avg "$W"; old stem_gen.py; for f in frame gain level2 control2 aniso tree treefit axes world; do py $f "$W" > $D/$f.txt; done
old cube_version.py; py cube_version_score "$W" > $D/cube_version.txt
py point_tree > $D/point_tree.txt; py point_grid "$W" > $D/point_grid.txt; old point_ball.py; for f in point_miss point_plane; do py $f "$W" > $D/$f.txt; done; py first192 "$W" > $D/first192.txt
old locus_gen.py; py locus_score "$W" "$R" > $D/locus_score.txt; old locus_gen2.py; py locus_score "$W" "$R" l2 > $D/locus_score2.txt
old squeezed.py; py last_checks "$W" > $D/last_checks.txt; py figures "$W"
