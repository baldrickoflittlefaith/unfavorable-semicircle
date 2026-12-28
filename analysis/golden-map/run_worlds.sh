#!/bin/sh
# run_worlds.sh GPUPYTHON FOLDER : Earth with every target, then the panel on each invented world. One process at a time.
P="$1"; D="$2"; A=analysis/golden-map
[ -f $D/earth-fit.npz ] || { { [ -f $D/earth-scan.npz ] || nice $P -u -B $A/scan.py $D/shapes.npz $D/worlds/earth.npz $D/earth-scan.npz all9 PANEL; } && nice $P -B $A/refine.py $D/shapes.npz $D/worlds/earth.npz $D/earth-scan.npz $D/earth-fit.npz; }
[ -f $D/drawn-fit.npz ] || { nice $P -u -B $A/scan.py $D/drawn.npz $D/worlds/earth.npz $D/drawn-scan.npz all9 && nice $P -B $A/refine.py $D/drawn.npz $D/worlds/earth.npz $D/drawn-scan.npz $D/drawn-fit.npz 0 3; }
[ -f $D/others-fit.npz ] || { nice $P -u -B $A/scan.py $D/shapes.npz $D/worlds/earth.npz $D/others-scan.npz five "G top left" "G top right" "G bottom left" "H top left" "H top right" "H bottom" && nice $P -B $A/refine.py $D/shapes.npz $D/worlds/earth.npz $D/others-scan.npz $D/others-fit.npz; }
for w in $D/worlds/w*.npz; do n=$(basename $w .npz); [ -f $D/$n-fit.npz ] || { nice $P -u -B $A/scan.py $D/shapes.npz $w $D/$n-scan.npz all9 PANEL | tail -1 && nice $P -B $A/refine.py $D/shapes.npz $w $D/$n-scan.npz $D/$n-fit.npz; }; done
