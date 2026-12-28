#!/bin/sh
# run_added.sh GPUPYTHON FOLDER : after run_worlds.sh
P="$1"; D="$2"; A=analysis/golden-map
nice $P -B $A/drawn_lines.py $D/worlds/earth.npz $D/dlines.npz $A/drawn-lines-truth.json
nice $P -u -B $A/scan.py $D/dlines.npz $D/worlds/earth.npz $D/dlines-scan.npz five | tail -1 && nice $P -B $A/refine.py $D/dlines.npz $D/worlds/earth.npz $D/dlines-scan.npz $D/dlines-fit.npz 3
for n in earth w00 w01 w02 w03 w04 w05 w06 w07 w08 w09 w10 w11 w12 w13 w14 w15 w16 w17 w18 w19; do nice $P -B $A/refine_europe.py $D/shapes.npz $D/worlds/$n.npz $D/$n-scan.npz $D/$n-europe.npz; done
