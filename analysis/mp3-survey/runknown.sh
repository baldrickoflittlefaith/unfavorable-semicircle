#!/bin/bash
# bash runknown.sh WORK PYTHON : the comparison sounds, 3 at a time.  Needs ffmpeg, lame, fluidsynth, espeak-ng, gcc.
set -e; ulimit -v 4000000; export OPENBLAS_NUM_THREADS=1; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; W=$(cd "$1" && pwd)
gcc -O3 -march=native -ffast-math -shared -fPIC -o "$W/grid.so" "$H/grid.c" -lm; export GRIDSO="$W/grid.so"; Y="nice $2 -IB $H/known.py $W"
[ -f "$W/saints_0.f32" ] || $Y sources
$Y places > "$H/places.tsv"
for t in codecs lengths treble lengths2 treble2; do for i in 0 1 2; do $Y $t $i > "$W/$t.$i" & done; wait; sort "$W/$t".? > "$H/$t.tsv"; done
