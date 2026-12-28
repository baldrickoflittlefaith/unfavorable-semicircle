#!/bin/sh
# All of it, from the project root:  sh analysis/depth-order/run.sh WORKFOLDER DEPTHWORK VENV NEMO BUCKEYE
# DEPTHWORK holds long_clips.npz and long_snd.npz from analysis/depth/run.sh. VENV: python of voice-hunt's environment. NEMO: python with nemo. BUCKEYE: folder of the corpus's s03.zip and so on.
set -e; W=$1; K=$2; V=$3; NE=$4; B=$5; D=analysis/depth-order; H=analysis/voice-hunt; mkdir -p $W/left; export OPENBLAS_NUM_THREADS=2 HF_HUB_OFFLINE=1
L="one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"; F="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"
P() { (ulimit -v 4000000; nice python3 -B -I "$@"); }
P $D/edges.py "$L" $K/long_clips.npz $K/long_snd.npz $W/edges.npz; P $D/edges.py "$L" $K/long_clips.npz $K/long_snd.npz $W/edges_left.npz left
P $D/gap.py $W/edges.npz "$F"; P $D/fold.py $W/edges.npz $W/ends.npz $W/fold.npz > $D/fold.txt; P $D/events.py $W/edges.npz $W/fold.npz $W/ev.npz > $D/events.txt
P $D/score.py $W/ends.npz $W/edges.npz tune > $D/tune.txt
P $D/combine.py $D $W/edges.npz $W/fold.npz $W/ev.npz $W/best.json > $D/tune3.txt        # 15 minutes
P $D/heldout.py $D $W/edges.npz $W/fold.npz $W/ev.npz > $D/heldout.txt; P $D/tenth.py $W/edges.npz $W/fold.npz "$F" > $D/tenth.txt
S="systemd-run --user --scope -q -p"
$S MemoryMax=4G nice $V -B -I $D/speechlike.py $H $W/edges.npz $W/fold.npz $D/speechlike.tsv
$S MemoryMax=4G nice $V -B -I $D/sameword.py $W/edges.npz $W/fold.npz $W/ev.npz "$B" $H/inputs/voice-reading-16k.npy viewer/review/segments.json $W/sw.npz > $D/sameword.txt
$S MemoryMax=4G nice $V -B -I $D/sameword.py $W/edges_left.npz $W/fold.npz $W/ev.npz "$B" $H/inputs/voice-reading-16k.npy viewer/review/segments.json $W/sw_left.npz $H > $D/sameword_left.txt
$S MemoryMax=4G nice $V -B -I $D/join.py $W/edges.npz $W/fold.npz "$F" $W/sw.npz $W > $D/join.txt; $S MemoryMax=4G nice $V -B -I $D/join.py $W/edges_left.npz $W/fold.npz "$F" $W/sw_left.npz $W/left $H > $D/join_left.txt
P $D/leftright.py $W/cuts.txt "$F" "$L" > $D/leftright.txt; P $D/describe.py $W > $D/describe.txt
f() { ffmpeg -v error -y -i $1 $3 $D/$2; }; f $W/joined.wav DEPTH-ten-in-order.flac; f $W/joined.wav DEPTH-ten-in-order.mp3 "-b:a 96k"; f $W/left/joined_clean.wav DEPTH-ten-in-order-left-cleaned.mp3 "-b:a 96k"; f $W/left/word.wav DEPTH-word-averaged-left-cleaned.mp3 "-b:a 96k"
$S MemoryMax=4G nice $V -B -I $D/treat.py $H $W $W/tr one-offs/second-channel/JALVINSACH* archive-org/unfavorablesemicircle_201912/youtube2/♐LOCUS\ 0-*
$S MemoryMax=8G nice $V -B -I $H/asr.py $D/whisper.tsv $W/tr/*.wav; $S MemoryMax=8G nice $NE -B -I $H/parakeet.py $D/parakeet.tsv $W/tr/*.wav; P $D/agree.py $D/whisper.tsv $D/parakeet.tsv > $D/agree.txt
