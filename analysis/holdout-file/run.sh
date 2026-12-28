#!/bin/bash
# bash analysis/holdout-file/run.sh WORK PYTHON TORCHPYTHON : all steps in order. WORK = an empty folder (4 GB). PYTHON needs numpy, scipy, matplotlib; TORCHPYTHON torch and scipy. From the project's folder. Not run from start to finish in one go.
set -e; W=$1; P="nice $2 -B"; T="nice $3 -B"; A=analysis/holdout-file; V=one-offs/second-channel; export OMP_NUM_THREADS=2; mkdir -p $W
nice ffmpeg -v error -i $V/HOLDOUT.webm -vn -c:a pcm_f32le -f f32le $W/h.f32
nice ffmpeg -v error -i $V/RESET_STRANGE_YD-234123114.mp4 -vn -c:a pcm_f32le -f f32le $W/r.f32
gcc -O3 -march=native -shared -fPIC -o $W/adpcm.so analysis/harvest-bytes/adpcm.c -lm; gcc -O3 -march=native -shared -fPIC -o $W/adpcm_cut.so $A/adpcm_cut.c -lm
$P $A/edges.py $W/h.f32 $W/edges.npz; $T $A/copies.py $W/h.f32 $W/edges.npz $W/copies.npz; $P $A/kinds.py $W/copies.npz $W/edges.npz $W/kinds.npz
$P $A/row.py $W/kinds.npz; $P $A/key.py $W/kinds.npz; $P $A/letters.py $W/h.f32 44100 $W/kinds.npz $W/key.npy $W/edges.npz $W/letters.npz
$P $A/split.py $W/h.f32 $W/edges.npz $W/kinds.npz $W/letters.npz; $P $A/text.py $W/kinds.npz $W/key.npy $W/letters.npz $W/edges.npz $W/r.f32
$P $A/points.py $W/letters.npz $W/key.npy $W/points.npz || true   # prints its table, then stops at saving
$P $A/points2.py $W/letters.npz $W/key.npy; $P $A/formats.py $W/letters.npz $W/key.npy $W/adpcm.so; $P $A/formats2.py $W/letters.npz $W/key.npy $W/adpcm_cut.so
$P $A/bytes8.py $W/letters.npz $W/key.npy $W/bytes8.npz; $P $A/kernel.py $W/letters.npz $W/key.npy sinc 20 30; $P $A/bytes_all.py $W/letters.npz $W/key.npy $W/kernel.npy $W/bytes.npz
$P $A/numbers16.py $W/letters.npz $W/key.npy $W/kernel.npy $W/bytes.npz $W/numbers.npz; $P $A/edge.py $W/letters.npz $W/key.npy $W/bytes.npz $W/numbers.npz
$P $A/numbers_test.py $W/bytes.npz $W/key.npy; $P $A/order.py $W/letters.npz $W/key.npy $W/kinds.npz $W/bytes.npz $W/numbers.npz
$P $A/control.py $W $W/kinds.npz $W/adpcm.so
for k in bytes vox ima; do $P $A/letters.py $W/ours_$k.f32 44100 $W/ours_kinds.npz $W/key.npy $W/ours_edges.npz $W/ours_$k.npz; $P $A/formats2.py $W/ours_$k.npz $W/key.npy $W/adpcm_cut.so " e"; $P $A/pairs.py $W/ours_$k.npz $W/key.npy "OURS, $k"; done
$P $A/pairs.py $W/letters.npz $W/key.npy HOLDOUT; $P $A/family.py $W/adpcm.so; $P $A/family2.py $W/adpcm.so $W/bytes.npz $W/key.npy
$P $A/letters.py $W/r.f32 48000 $W/kinds.npz $W/key.npy $W/edges.npz $W/reset.npz 3484; $P $A/reset2.py $W/letters.npz $W/reset.npz $W/key.npy
$T $A/elsewhere.py $W/letters.npz $W/key.npy analysis/side-difference/list.tsv $W/elsewhere.tsv
$P $A/decoded_control.py $W/ours_bytes.npz $W/key.npy $W; $T $A/decoded.py $W/ours_b.npz $W/key.npy - - $W/ours_sound.f32
$T $A/decoded.py $W/bytes.npz $W/key.npy analysis/side-difference/list.tsv $W/decoded.tsv
$P $A/figure.py $W/h.f32 $W/letters.npz $W/key.npy $W/kinds.npz $W/bytes.npz $A/spelled.png
