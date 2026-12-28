# From the project folder: sh analysis/harvest-bands/run.sh WORK    Needs numpy, scipy, matplotlib, ffmpeg with libvpx; gdal and the network for ground.py. About 40 minutes, under 3 GB.
P="nice ${PY:-python3} -B"; A=analysis/harvest-bands; W="$1"; export OMP_NUM_THREADS=1; mkdir -p "$W"
$P $A/octree.py > $A/octree.txt; for f in inner rows phase fold hatch jumps heights others; do $P $A/$f.py > $A/$f.txt; done
$P $A/slab.py "$W" 7 8; for f in model_fit corners row700 sim sim2; do $P $A/$f.py "$W" > $A/$f.txt; done
$P $A/ground.py "$W" 12 > $A/ground.txt; $P $A/ground.py "$W" 12 panels > $A/panels.txt; $P $A/figure.py
