#!/bin/sh
# From this folder:  sh run.sh PORT_VIDEO SCRATCH_FOLDER [PYTHON]      numpy, scipy, Pillow, ffmpeg, ffprobe, console fonts of the package kbd
export OMP_NUM_THREADS=1; V=$1; S=$2; P="nice ${3:-python3} -B"
$P picture.py "$V" "$S" > pixels.txt
$P read_bits.py "$S/port.npy" ../shared-sources/set.npz ../hunt/kept/dictionary/hunspell/en_US.dic > bits.txt
$P structure.py "$S/port.npy" "$S/frames.npy" "$V" > structure.txt
$P glyphs.py "$S/port.npy" ../shared-sources/set.npz > glyphs.txt
$P draw.py "$S/port.npy" bottom-rows.png
