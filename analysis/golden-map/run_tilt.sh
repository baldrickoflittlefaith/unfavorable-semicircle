#!/bin/sh
# run_tilt.sh PYTHON GPUPYTHON FOLDER : the slanted view, about 20 minutes. FOLDER needs ne50/, worlds/, shapes.npz and earth-fit.npz, made by the first steps of run.sh.
# The second route alone needs only numpy and Pillow and the files kept here: python3 -B analysis/golden-map/second_route.py
C="$1"; P="$2"; D="$3"; A=analysis/golden-map
$P -B $A/tilt.py $D/shapes.npz $D/worlds $D europe > $A/tilt-europe.txt; cp $D/europe-tilt.json $A/
$P -B $A/tilt.py $D/shapes.npz $D/worlds $D controls > $A/tilt-controls.txt
$P -u -B $A/tilt.py $D/shapes.npz $D/worlds $D windows 150 80 > $A/tilt-windows.txt
$C -B $A/tilt_chance.py > $A/tilt-chance.txt; $C -B $A/placings.py $D
$C -I -B $A/second_mask.py $D/ne50 $A/europe-land.png; $C -B $A/second_route.py > $A/second_route.txt
$P -B $A/tilt_figure.py $D/shapes.npz $D/worlds $D $A/golden-map-tilt.png > $A/tilt-features.txt
