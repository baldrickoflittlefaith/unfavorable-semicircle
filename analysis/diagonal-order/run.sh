#!/bin/sh
# sh analysis/diagonal-order/run.sh WORK BLENDER_PYTHON PYTHON   from the project folder, one process at a time, about 45 minutes. Put together afterwards from the commands used; not run from start to end.
# WORK: empty folder, 2 GB. BLENDER_PYTHON has bpy==4.2.23, PYTHON has numpy, scipy, numba, matplotlib. Blender's sphere operator (list "rings") gives another order at every run.
set -e; export WORK=$1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR=$1/nb; D=analysis/diagonal-order; P="nice $3 -B"; V="one-offs/second-channel/♐DIAGONAL-9m3XuGbURi4.webm"
nice ffmpeg -nostdin -v error -y -i "$V" -an -fps_mode passthrough -f rawvideo -pix_fmt yuv420p "$WORK/v.yuv"; ffprobe -v error -select_streams v -show_entries packet=size,flags,pts_time -of csv=p=0 "$V" > "$WORK/packets.csv"
nice "$2" -B $D/make.py "$WORK" > $D/make.txt; nice "$2" -B $D/make.py "$WORK" two > $D/make-b.txt; $P $D/reorder.py > $D/reorder.txt
$P $D/send.py rings ico remesh decimate mirror screw metaball cubes remesh2 cache tipsify strips spread walk rings2 cache-b tipsify-b strips-b spread-b walk-b rings2-b ico-b decimate-b remesh2-b remesh-b metaball-b cubes-b > $D/send.txt
M="v-rings v-ico v-remesh v-decimate v-mirror v-screw v-metaball v-cubes"; S="slim-0 slim-1 slim-2 slim-3"
$P $D/orders.py diagonal $M $S v-remesh2 > $D/orders.txt; $P $D/table.py > $D/table.txt; $P $D/pairs.py diagonal v-remesh2 $M $S > $D/pairs.txt
$P $D/halving.py v-remesh diagonal v-cubes v-metaball v-decimate v-ico v-rings v-mirror v-screw slim-0 slim-3 v-remesh2 > $D/halving.txt; $P $D/grid.py made-cubes v-cubes made-remesh2 v-remesh2 v-decimate v-metaball v-ico diagonal $S > $D/grid.txt
$P $D/kinds.py > $D/kinds.txt; $P $D/beat.py > $D/beat.txt; $P $D/part.py > $D/part.txt
for a in "breadth 8 400" "stem 3 3400" "locus 8 14300" "v-mirror 3 13700" "v-screw 3 13700" "v-rings2 3 13500" "diagonal 3 13700 20" "slim-0 8 6200 20" "slim-1 8 6200 20" "slim-2 8 6200 20" "slim-3 8 6200 20" "stem 0.8 3400" "locus 8 14900"; do $P $D/lags.py $a; done > $D/lags.txt
$P $D/slim_known.py > $D/slim_known.txt; $P $D/figure.py > $D/far.txt
