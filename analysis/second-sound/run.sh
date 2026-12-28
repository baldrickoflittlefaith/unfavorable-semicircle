#!/bin/sh
# run.sh PYTHON WORK : run in this folder. WORK is a large empty folder outside the project. Written afterwards; not run from start to finish.
# words.py, tones.py and look.py hold the path of the work folder or expect files made by the steps before them.
P=$1 W=$2
$P -B pair.py > pair.txt; $P -B long.py > long.txt; $P -B tones.py > tones.txt      # question 4
$P -B overlap.py > overlap.txt; $P -B overlap_all.py > overlap_all.txt
$P -B bursts.py > bursts.txt; $P -B tempo.py > tempo.txt                            # question 1, short noises
$P -B slow.py > slow.txt                                                            # question 1, held levels
$P -B clock.py > clock.txt; $P -B lines2054.py > lines2054.txt; $P -B loop.py > loop.txt   # question 3
$P -B short.py $W controls > short_controls.txt; $P -B short.py $W real > short.txt # question 2, handshake and voice
$P -B library.py $W/lib1 controls > library_controls.txt; $P -B library.py $W/lib1 real > library.txt   # question 2, the other soundtracks
$P -B twitter_sounds.py > $W/twitter.tsv                                            # the later Twitter series (needs the folder of the Twitter archive as argument)
$P -B words.py > words.txt                                                          # missed its known case, not used
$P -B icons.py $W planted > icons_planted.txt
for s in belt hull brine broad brill; do $P -B icons.py $W $s BRINE_BYTES > icons_$s.txt; done     # BRINE_BYTES: folder b of analysis/brine-rows/run.sh
$P -B seam.py $W > seam.txt
