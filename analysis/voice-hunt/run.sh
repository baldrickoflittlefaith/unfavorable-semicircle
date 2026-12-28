#!/bin/bash
# run.sh VENV_PYTHON NEMO_PYTHON OUT : repeats every test in this folder, from the project folder. About 2.5 hours of GPU time (16 GB).
set -e; H=analysis/voice-hunt; PY="nice $1 -I"; NE="nice $2 -I"; O=$3; mkdir -p "$O/scan"; export OMP_NUM_THREADS=2
SEG=viewer/review/segments.json; TPL=$H/inputs/voice-reading-16k.npy
A="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"; T="$A/Twitter"
# 0. catalogue and one row per distinct soundtrack (OUT/items.tsv); should equal inputs/items.tsv apart from folder names
python3 -I $H/catalogue.py $O/long.tsv one-offs brine stabilitory-newing-BROTHER stabilitory-newing-BELT archive-org/youtube-VnKjjBgF3Vc archive-org/unfavorablesemicircle_201912/youtube2 "$A/Third YouTube" "$A/First Youtube"
python3 -I $H/catalogue.py $O/tw.tsv "$T/"*.mp4 "$T/CAB series" "$T/MUL series" "$T/FMI series"
python3 -I $H/catalogue.py $O/reup.tsv sources/web-finds/youtube-reuploads sources/web-finds/tomasf.se
$PY $H/items.py $O analysis/season15/inputs/noise.pkl $O/long.tsv $O/tw.tsv $O/reup.tsv
# 1. speech detector + sound tagger
$PY $H/scan.py $H $O/items.tsv $O/scan
# 2. the 36 known clips, nine speeds for short files, speed 1 for long ones; fine speeds for 574016
$PY $H/known.py $O/items.tsv $TPL $SEG $O/known_short.tsv 200
SPEEDS=1 $PY $H/known.py $O/items.tsv $TPL $SEG $O/known_long.tsv 1e9 200
grep 574016 $O/items.tsv > $O/one.tsv; SPEEDS=$(python3 -c "print(','.join('%.4f'%(.45*1.004**i) for i in range(480)))") $PY $H/known.py $O/one.tsv $TPL $SEG $O/known_fine.tsv
mkdir -p $O/w574; $PY $H/words574016.py "$(cut -f7 $O/one.tsv)" $TPL $SEG $O/w574
$PY $H/rank2.py $O/items.tsv $O/scan $O/known_short.tsv,$O/known_long.tsv $O/rank
# 3. votes of two recognisers over 30 treatments of 63 windows
bash $H/vote.sh $O/items.tsv $O/vote "$1" "$2"; python3 -I $H/votes.py $H $O/items.tsv $O/vote/parakeet.tsv $O/votes.tsv
# 4. best windows: cut, transcribe
python3 -I $H/pick.py $O/rank-windows.tsv.gz 70 $O/cand.tsv; $PY $H/cut.py $H $O/items.tsv $O/cand.tsv $O/cand; $NE $H/parakeet.py $O/cand-parakeet.tsv $O/cand/*.wav; $PY $H/asr.py $O/cand-whisper.tsv $O/cand/*.wav
# 5. NATO alphabet, reuse of pieces, scrambler inversion
$PY $H/lexicon.py $H $O/items.tsv $H/lexicon-windows.tsv 400
$PY $H/reuse.py $O/items.tsv $H/pieces.tsv $O/reuse.tsv '^(?!CLIP)(?!.*(LOCUS [1-9]|MOTH [1-9]|BRILL 5|CAB))'
$PY $H/invert.py $H $O/items.tsv $O/invert.tsv 1700
# 6. closer looks: one stretch in many treatments through the recognisers (id channel start seconds speeds)
var() { d=$O/$1; mkdir -p $d; shift; $PY $H/variants.py $H $O/items.tsv $d "$@"; }
both() { $NE $H/parakeet.py $O/$1-parakeet.tsv $O/$1/*.wav; $PY $H/asr.py $O/$1-whisper.tsv $O/$1/*.wav; }
for c in mix left right; do for t in "0 12" "8 12" "16 12" "24 12" "32 12" "24 19"; do var crem 6352ce28 $c $t 0.9,1,1.12; done; done; both crem
var zufcho 2a37b126 left 0.3 2.6; both zufcho
for t in 0 8 16 24 32 40; do var rapidlone 672181b2 mix $t 12 0.9,1,1.12; done; var rapidlone 2f5b8e9a mix 8.6 3.2 0.8,0.9,1,1.12; both rapidlone
for t in "0 7" "5 8" "11 8" "0 22"; do for c in left right; do var n574016 eef381a0 $c $t 0.9,1,1.12,1.3; done; done; both n574016
for t in 440 449 454 612 620 905 2963; do var broad 56a18b3b mix $t 10 0.75,0.85,1,1.15,1.3; done; both broad
f() { awk -F'\t' -v i=$1 '$1==i{print $7}' $O/items.tsv; }
ffmpeg -nostdin -v error -y -i "$(f 56a18b3b)" -ac 1 -ar 16000 $O/broad16.wav; $PY $H/vadline.py $H $O/broad16.wav > $O/broad-speech-detector.txt
# 7. BROAD excerpts searched for the other known speech at 180 speeds; characters in BRILL 49999 and HARVEST
: > $O/bx.tsv; for x in 430,45 700,30 1154,30 2955,30; do s=${x%,*}; ffmpeg -nostdin -v error -y -ss $s -t ${x#*,} -i "$(f 56a18b3b)" -c:a pcm_s16le $O/bx_$s.wav; printf "bx_$s\t44100\t1\t${x#*,}\t1\tBROADX $s\t$O/bx_$s.wav\n" >> $O/bx.tsv; done
grep -E '^(2a37b126|2f5b8e9a|6352ce28|cd92ddab|ce4089ca|638dfa2d)' $O/items.tsv >> $O/bx.tsv
$PY $H/reuse.py $O/bx.tsv $H/pieces2.tsv $O/reuse_b.tsv BROADX $(python3 -c "print(','.join('%.4f'%(.7*1.004**i) for i in range(180)))")
$PY $H/spell49999.py "$(f df4592fd)" $TPL $SEG > $O/brill49999-characters.txt
$PY $H/margin.py "$(f f37feab9)" $TPL $SEG 1.1 416.9 738.3 4128.7 12075.6 16985.1 22414.4 23584.7 5000 9000 > $O/harvest-characters.txt
# 8. how many seconds have sound
$PY $H/sound.py $O/items.tsv $O/sound.tsv
