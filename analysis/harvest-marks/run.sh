#!/bin/sh
# sh analysis/harvest-marks/run.sh WORK : everything, from the project folder. WORK is an empty folder for the decoded frames. Needs numpy, Pillow and ffmpeg; about 50 minutes. Put together afterwards; its lines were run one by one.
set -e; export OMP_NUM_THREADS=1; D=analysis/harvest-marks; W=$1; T="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube"
nice python3 -B $D/decode.py one-offs/second-channel/*HARVEST-*.webm "$W/harvest.npy"
for n in PORT RUN NODE; do nice python3 -B $D/decode.py "$T/♐$n.mp4" "$W/$n.npy"; done
nice python3 -B $D/read.py "$W" > $D/read.txt
nice python3 -B $D/others.py > $D/others.txt
nice python3 -B $D/layout.py "$W" > $D/layout.txt
nice python3 -B $D/random_test.py 10000 > $D/random.txt
nice python3 -B $D/picture.py > $D/picture.txt
nice python3 -B $D/elsewhere.py > $D/elsewhere.txt
nice python3 -B $D/codes.py 1000 > $D/codes.txt
nice python3 -B $D/bars.py 1000 > $D/bars.txt
nice python3 -B $D/reverse.py 1000 > $D/reverse.txt
nice python3 -B $D/elsewhere2.py > $D/elsewhere2.txt
nice python3 -B $D/masks.py > $D/masks.txt
nice python3 -B $D/jalvinsach.py > $D/jalvinsach.txt
nice python3 -B $D/stack.py > $D/stack.txt
nice python3 -B $D/longer.py > $D/longer.txt
nice python3 -B $D/longer_codes.py > $D/longer_codes.txt
nice python3 -B $D/lead_check.py > $D/lead_check.txt
nice python3 -B $D/figure.py
nice python3 -B $D/figure2.py
