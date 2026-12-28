#!/bin/bash
# Repeats the main measurements of the page BRINE from the files held, in about five minutes. Run from the project folder:   bash analysis/brine-page/v2/repeat.sh PYTHON      PYTHON has numpy, scipy and matplotlib; ffmpeg is needed.
# The MP4 copies must be in extracted-brine-mp4 (the page gives the command that takes them from the RAR file).
set -e; P="$1"; A=archive-org/unfavorable-semicircle-archive; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
echo "== clock (0.079 to 0.142 at 5,000, at most 0.010 elsewhere) and sides"; nice "$P" -B analysis/brine-page/v2/measure.py
echo "== pictures and sounds; 66 blocks at 0.9 or more, table 0.75"; nice "$P" -B analysis/brine-page/v2/figures.py
echo "== licence text: 0.902, reversed 0.064 (WAV); 0.872 (WebM)"; for f in sources/web-finds/tomasf.se/20250820222836_BRINE0.wav "brine/BRINE 0-cSHu0M0jJRI.webm"; do nice "$P" -B analysis/brine-program/lead_check.py "$f"; done
echo "== upper edge in eleven videos: 3 dB at 2,367 to 2,386 Hz, 20 dB at 2,419 to 2,426 Hz"; nice "$P" -B analysis/resampler/lead_check.py
echo "== both copies against DEPTH: MP4 0.986 to 0.997, WebM 0.977 to 0.994"; nice "$P" -B analysis/better-copies/lead_check.py $A/extracted-brine-mp4
