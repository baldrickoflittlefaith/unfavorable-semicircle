#!/bin/sh
# Repeats the counts and figures of the GOLDEN page. From the project folder: sh analysis/golden-page/run.sh PY WORK
# PY = a Python with numpy, scipy and Pillow; WORK = a folder for two temporary files. About 3 minutes. Prints everything, changes only the figures in analysis/golden-page/.
set -e; PY=$1; W=$2; A=analysis; f="one-offs/second-channel/♐GOLDEN-c2kTtzjAtf8.webm"; run() { echo "== $*"; nice "$PY" "$@"; }
run -B $A/golden-page/frames.py "$W/golden-from-video.png"          # the video to the picture
run -B $A/golden-page/facts.py                                      # counts by pixel position
run -B $A/woven-rule/lead_check.py sources/community-wiki/docs/june_22_GOLDEN_version.png   # the value 128, counted separately
run -B $A/golden-page/rectangle.py                                  # the rectangle in DUAL
run -I $A/dual-lock/check/golden_dual_slides.py                     # the 345 points
run -I $A/speckle/build.py "$W/pics.npz" > /dev/null                # every picture at its true size
run -B $A/golden-stripes/lead_check.py "$W/pics.npz"                # the stripes
run -B $A/woven-sources/lead_check.py "$W/pics.npz"                 # the strip
run -B $A/loops/lead_loops.py GOLDEN "$f" 6361.361199 7300 10500    # the repeated sound
run -B $A/loops/lead_loops.py GOLDEN "$f" 4273.529599 3000 5400
run -B $A/golden-page/figures.py
