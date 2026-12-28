#!/bin/sh
# run.sh CPUPYTHON GPUPYTHON FOLDER : everything, from the project folder. About 3.5 hours; GPU memory about 1.1 GB. FOLDER needs ne50/ and ne110/ (Natural Earth GeoJSON):
#  for r in 50 110; do for f in land lakes admin_0_boundary_lines_land rivers_lake_centerlines; do curl -o FOLDER/ne$r/$f.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_${r}m_$f.geojson; done; done
C="$1"; P="$2"; D="$3"; A=analysis/golden-map; mkdir -p $D/worlds
(ulimit -v 6000000; $C -B $A/shapes.py $D/shapes.npz) > $A/shapes.txt
$P -I -B $A/worlds.py $D/ne50 $D/ne110 $D/worlds 20 > $A/worlds.txt
(ulimit -v 6000000; $C -B $A/lines.py $D/worlds/earth.npz $D/lines.npz > $A/lines.txt; $C -B $A/long_lines.py $D/lines.npz > $A/long_lines.txt)
$P -B $A/drawn.py $D/shapes.npz $D/worlds/earth.npz $D/drawn.npz $A/drawn-truth.json
sh $A/run_worlds.sh $P $D; sh $A/run_added.sh $P $D; $P -B $A/score.py $D > $A/score.txt
$P -B $A/europe_null.py $D/shapes.npz $D/worlds $D/null.npz 150 80 > $A/europe_null.txt
$P -B $A/france_drawn.py $D/shapes.npz $D/worlds $D/earth-fit.npz > $A/france_drawn.txt
$P -B $A/figure.py $D $A/golden-map.png > $A/placement.txt
