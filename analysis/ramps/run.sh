#!/bin/sh
# Repeats every test in this folder, from the project folder:  sh analysis/ramps/run.sh        (about 10 minutes, one core)
# Printed results go to analysis/ramps/results/NAME.txt; arrays passed between scripts go to analysis/ramps/work (safe to delete).
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=2; mkdir -p results work; C=../../viewer/composites; S=$C/series; O=$C/one-offs
go() { n=$1; shift; echo "$n"; nice -n 19 python3 -I "$@" > results/$n.txt 2>&1 || echo "FAILED $n"; }
D=$(for i in 0 1 2 3 4 5 6 7 8 9; do echo $S/dual-$i.rgb; done); L=$(for i in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do echo data/locus-$i.s2.rgb; done)
go moth-model model.py
go moth-residual residual.py 0 20 41 47 55
go moth-gap moth48.py
go moth-path path.py
go moth-round path_picture.py
go fend-charts fend.py
go fend-silhouette fend_silhouette.py
go fend-solid solid.py fend-solid.png 1 600 "0,-90;20,-40;200,-40;20,40" work/fendrest.rgb
go tree-orders box.py
go dual-solid solid.py dual-solid-six-sides.png 2 700 "0,90;0,-90;0,0;90,0;30,35;210,-35" $D
go dual-tail dualtail.py
go histmatch histmatch.py
go locus-pieces locus_pieces.py
go locus-solid solid.py locus-whole-six-sides.png 1 560 "0,90;0,-90;0,0;90,0;30,35;210,-35" $L
go places-1 colourplace.py colours-as-places-dual-locus-golden-harvest.png 1 $D + $S/locus-0.rgb + $O/golden.rgb + $O/harvest.rgb
go places-2 colourplace.py colours-as-places-fond-broad-clean-stem-slim.png 1 $S/fond-?.rgb + $S/broad-?.rgb + $S/clean-?.rgb + $O/stem.rgb + $S/slim-?.rgb
go places-3 colourplace.py colours-as-places-n-brill-holdout-jalvinsach-loyal-rapid.png 1 $O/n-brill.rgb + $O/holdout.rgb + $O/jalvinsach.rgb + $O/loyal.rgb + $O/rapid.rgb
go breadth-signals breadth.py
go breadth-rings breadth_rings.py
go golden-band golden_band.py
go golden-phrases golden_text.py
go golden-drawn golden_drawn.py
[ "$1" = quick ] || go golden-words golden_words.py 1000000
