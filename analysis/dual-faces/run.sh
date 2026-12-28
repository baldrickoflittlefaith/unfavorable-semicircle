#!/bin/sh
# From the project folder: sh analysis/dual-faces/run.sh WORK OLD BPY PYTHON CAGES LUTS     Put together afterwards; the steps were run one by one.
# WORK: empty folder. OLD: folder with snap/ (blender-old.txt) and an empty work/. BPY: python with bpy==4.2.23. PYTHON: numpy, scipy, numba, matplotlib.
# CAGES: written by analysis/cullet-blender/cages.py. LUTS: skimage/measure/_marching_cubes_lewiner_luts.py
W=$1; O=$2; B=$3; P="nice $4 -B"; D=analysis/dual-faces; L=$O/work; ulimit -v 9000000; new() { f=$(pwd)/$D/$1; (cd $L && nice $B -B $f -- new); }; old() { sh $D/old.sh $O "$@"; }
$P $D/decode.py $W > $D/decode.txt; $P $D/jumps.py $W > $D/jumps.txt; $P $D/charts.py $W > $D/charts.txt; $P $D/charts2.py $W > $D/charts2.txt
old tri.py | grep RESULT > $D/tri.txt; old tools.py | grep RESULT > $D/tools.txt; for s in make chains unsub; do old $s.py old; new $s.py; done; $P $D/claims.py $L $5 > $D/claims.txt
$P $D/sheet_in.py $W $L; old sheet.py; sed 's/for D,mode in (.*:$/for D,mode in ((8,"BLOCKS"),):/' $D/sheet.py > $D/tmp_b.py; old tmp_b.py; rm $D/tmp_b.py
$P $D/sheet_cmp.py $W $L > $D/sheet.txt; $P $D/match.py $W $L > $D/match.txt; $P $D/control_fend.py $W $L > $D/control-fend.txt; $P $D/spread.py $W $L; old spread.py | grep RESULT > $D/spread.txt
for d in 7 8 9; do $P $D/control.py $W $L $d; done > $D/control.txt; $P $D/place.py $W dual 8 13,23,12,123 remesh > $D/place.txt; $P $D/runs.py $W > $D/runs.txt
$P $D/signed.py $W $L > $D/signed.txt; $P $D/neigh.py $W $L > $D/neigh.txt; $P $D/repair.py $W > $D/repair.txt; $P $D/swing.py $W $L > $D/swing.txt; $P $D/confirm.py $W $L > $D/confirm.txt; $P $D/oldnew.py $L > $D/oldnew.txt
# kept as a record, withdrawn: $P $D/edges.py $W; $P $D/finger.py $L; $P $D/mc.py $6
$P $D/figure.py $W $L
$P $D/how_sent.py $W; $P $D/fend_model.py $W $L
