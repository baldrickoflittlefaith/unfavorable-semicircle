# sh analysis/remesh-order/run.sh WORK PYTHON BLENDER_PYTHON FACES      Put together afterwards from the commands used; not run from start to end. FACES: locus-faces.npy from analysis/slim-order/hands.py; locus-mean.npy beside it
W=$1; P="nice $2 -B"; B="nice $3 -B"; A=analysis/remesh-order; ulimit -v 4000000; export NUMBA_CACHE_DIR=$W/nb OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1; cp "$(dirname "$4")/locus-mean.npy" "$W/"
$P $A/data.py $W $4; $P $A/noise.py $W > $A/noise.txt; $P analysis/blender-real/meshes.py $W; $P $A/dense.py $W/in-d.npz 14 0.66
for m in SMOOTH BLOCKS SHARP; do $B $A/blend.py $W/in3.npz $W/coral-$m.npz $m 7 0.9; $B $A/blend.py $W/in-d.npz $W/dense-$m.npz $m 7 0.9; done
{ for s in coral-SMOOTH coral-BLOCKS dense-SMOOTH; do $P $A/fit.py $W $s 7 remesh "planes 021" morton; done; $P $A/fit.py $W locus 7 remesh morton sweep chunks axes "planes 021" "planes 102" "planes 120" "planes 201" "planes 210" "shuffled 64" shuffled; for d in 5 6 8; do $P $A/fit.py $W locus $d remesh; done; } > $A/fit.txt
$P $A/late.py $W > $A/late.txt; for s in "dense-SMOOTH" "dense-SMOOTH loose" "coral-SMOOTH"; do $P $A/video.py $W $s; done > $A/video.txt
for s in v-dense-SMOOTH v-coral-SMOOTH v-dense-SMOOTH-loose locus-cut; do $P $A/fit.py $W $s 7 remesh "planes 021" morton sweep; done > $A/video-fit.txt
{ for s in v-dense-SMOOTH v-coral-SMOOTH locus-cut; do $P $A/mesh.py $W $s remesh "planes 021" morton; done; $P $A/mesh.py $W v-dense-SMOOTH-loose remesh; $P $A/mesh.py $W locus remesh; } > $A/mesh.txt
$P $A/corners.py $W coral-SMOOTH coral-BLOCKS v-dense-SMOOTH v-coral-SMOOTH locus > $A/corners.txt; for s in v-dense-SMOOTH v-coral-SMOOTH v-dense-SMOOTH-loose locus-cut dense-SMOOTH locus; do $P $A/solid.py $W $s remesh; done > $A/solid.txt
for s in dense-SMOOTH locus; do $P $A/real.py $W $s mesh; $B $A/blend.py $W/r-$s.npz $W/b-$s.npz BLOCKS 7 0.9; $P $A/real.py $W $s compare; done > $A/real.txt
$P $A/instep.py $W > $A/instep.txt; $P $A/thin.py $W > $A/thin.txt; $P $A/cover.py $W > $A/cover.txt; $P $A/figure.py $W
