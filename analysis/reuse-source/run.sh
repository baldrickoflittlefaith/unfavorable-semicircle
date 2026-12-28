#!/bin/bash
# Everything, from the project folder:  bash analysis/reuse-source/run.sh PYTHON WORK     PYTHON needs scipy and matplotlib. WORK is an empty folder (about 200 MB). About 20 minutes on a busy machine.
set -e; ulimit -v 6000000; export OMP_NUM_THREADS=1; P="nice $1 -I -B"; W=$2; D=analysis/reuse-source; T="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter"; Y=archive-org/unfavorablesemicircle_201912/youtube2
# voice clips
$P $D/versions.py "$T" $W/twitter_versions.tsv > $D/versions.txt
$P $D/voice.py $W/twitter_versions.tsv "$T" $W controls > $D/voice_lineup.txt
$P $D/voice_read.py $W/voice_controls.npz > $D/voice_controls.txt; $P $D/voice_sharp.py $W/voice_controls.npz > $D/voice_sharp.txt; $P $D/voice_bands.py $W > $D/voice_bands.txt
$P $D/point_from_el.py $W > $D/point_from_el.txt
# handshake
ffmpeg -nostdin -v error -y -i one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm -t 3 -vn -ar 44100 -c:a pcm_f32le $W/harv.wav
ffmpeg -nostdin -v error -y -i "$Y/♐DUAL 5-yRm1LNID5sc.mp4" -t 3 -vn -ar 44100 -c:a pcm_f32le $W/dual.wav
$P $D/hs_step.py $W > $D/hs_step.txt; $P $D/hs_share.py $W > $D/hs_share.txt; $P $D/figure.py $W > $D/figure.txt
# pictures
$P $D/unposted.py > $D/unposted.txt; $P $D/later_half.py $W > $D/later_half.txt; $P $D/brill_gaps.py > $D/brill_gaps.txt
