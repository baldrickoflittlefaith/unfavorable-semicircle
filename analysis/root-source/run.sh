#!/bin/bash
# bash analysis/root-source/run.sh PYTHON WORK     PYTHON needs numpy, scipy, matplotlib. Needs ffmpeg and 7z. About 30 minutes and 12 GB in WORK. Put together from the commands that were run one by one.
set -e; ulimit -v 6000000; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; E=$(cd "$(dirname "$0")" && pwd); P=$E/../..; PY="nice $1"; mkdir -p "$2"/{k,ln}; cd "$2"; export LINES=ln/
A="$P/archive-org/unfavorable-semicircle-archive"; V=$(ls "$P"/archive-org/unfavorablesemicircle_201912/youtube2/*LOCUS\ 12-*.webm); V13=$(ls "$P"/archive-org/unfavorablesemicircle_201912/youtube2/*LOCUS\ 13-*.webm)
R="$A/extracted/Unfavorable Semicircle Archive/Third YouTube/♐ROOT.webm"; ff() { nice ffmpeg -nostdin -v error -y -threads 1 "$@"; }; RAW="-f f32le -ar 44100 -ac 1"; OP="-c:a libopus -b:a 96k"
7z e -y "$A/Unfavorable Semicircle Archive.rar" "Unfavorable Semicircle Archive/Second YouTube/LOCUS series/♐LOCUS 12.mp4"; M="♐LOCUS 12.mp4"
# LOCUS 12's two YouTube copies and the controls, first 9000 s
ff -i "$V" -map 0:a -ac 1 -t 9000 -f f32le V.f32; ff -i "$M" -map 0:a -ac 1 -t 9000 -f f32le A.f32; ff -i "$V13" -map 0:a -ac 1 -t 9000 -f f32le V13.f32
$PY - <<'Y'
import numpy as np
V, A, X = (np.memmap(n, "<f4", "r") for n in ("V.f32", "A.f32", "V13.f32")); n = len(A)-1600
((V[:n]+np.float32(1.0018)*A[1600:])/2).tofile("mean.f32"); (X[517:]*np.float32(.97)).tofile("orig.f32")
Y
ff $RAW -i V.f32 $OP k/K1.webm; ff -i k/K1.webm $OP k/K1twice.webm; ff $RAW -i A.f32 $OP k/K2.webm; ff $RAW -i V.f32 -c:a aac -b:a 192k k/3.m4a; ff -i k/3.m4a $OP k/K3.webm
ff $RAW -i A.f32 -c:a aac -b:a 192k k/4.m4a; ff -i k/4.m4a $OP k/K4.webm; ff $RAW -i mean.f32 $OP k/K5.webm; ff $RAW -i orig.f32 $OP k/K6.webm
ff $RAW -i orig.f32 -c:a aac -b:a 72k k/6A.m4a; ff $RAW -i orig.f32 -c:a libvorbis -q:a 2 k/6V.ogg; ff $RAW -i orig.f32 -c:a libvorbis -q:a 6 k/7V6.ogg
tail -c +1333 orig.f32 | nice ffmpeg -v error -y $RAW -i pipe:0 -c:a libvorbis -q:a 6 k/7B.ogg
pc() { $PY $E/pieces.py "$@"; }; T=8990
pc V.f32 cV.npy $T 0 $RAW; pc A.f32 cA.npy $T 1600 $RAW; pc orig.f32 6O.npy $T 0 $RAW; for k in K1 K1twice K3 K5 K6; do pc k/$k.webm $k.npy $T 0; done; for k in K2 K4; do pc k/$k.webm $k.npy $T 1600; done
pc k/6A.m4a 6A.npy $T 0; pc k/6V.ogg 6V.npy $T 0; pc k/7V6.ogg 7V6.npy $T 0; pc k/7B.ogg 7B.npy $T -333
pc "$V" V.npy 26205 0; pc "$M" A.npy 26205 1600; pc "$R" R.npy 26205 1706; ff -i "$V" -map 0:a -c copy V12.ogg
{ for k in K1 K2 K3 K4 K5 K1twice; do $PY $E/errors.py $k cV.npy cA.npy $k.npy; done; $PY $E/errors.py K6 6V.npy 6A.npy K6.npy; $PY $E/true_c.py 6V.npy 6A.npy 6O.npy; $PY $E/errors.py K7 7V6.npy 7B.npy K6.npy; $PY $E/true_c.py 7V6.npy 7B.npy 6O.npy; } > $E/controls.txt
$PY $E/errors.py ROOT V.npy A.npy R.npy > $E/root.txt
{ $PY $E/vorbis_step.py k/7V6.ogg 7V6.npy $T K6.npy; $PY $E/vorbis_step.py V12.ogg cV.npy $T K1.npy K3.npy K1twice.npy K2.npy K4.npy cA.npy; } > $E/step_controls.txt
$PY $E/vorbis_step.py V12.ogg V.npy 26205 R.npy > $E/step_root.txt; $PY $E/figure.py ln
