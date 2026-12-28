#!/bin/sh
# All of it, from the project root:  sh analysis/depth/run.sh EMPTYFOLDER      (about 30 minutes, then elsewhere.py about as long again)
set -e; ulimit -v 4000000; W=$1; D=analysis/depth; J=one-offs/twitter/depth-joined
L="$J/DEPTH concat full length-k77jUxAMAo0.mp4"; K="$J/DEPTH concat-EZjXKBDxSE0.mp4"; P="nice python3 -I"
{ $P $D/read_pictures.py "$K" $W/short.npz; $P $D/read_pictures.py "$L" $W/long.npz; } > $D/read_pictures.txt
{ $P $D/clips.py $W/short.npz $W/short_clips.npz; $P $D/clips.py $W/long.npz $W/long_clips.npz; } > $D/clips.txt
{ echo "== short"; $P $D/place.py $W/short_clips.npz; echo "== long"; $P $D/place.py $W/long_clips.npz; } > $D/place.txt
$P $D/place_short.py $W/short_clips.npz $W/long_clips.npz > $D/place_short.txt
$P $D/silent_and_table.py $W/short_clips.npz $W/long_clips.npz > $D/silent_and_table.txt
$P $D/harvest_exact.py > $D/harvest_exact.txt
$P $D/dots.py $W/long_clips.npz > $D/dots.txt
$P $D/sounds.py "$K" $W/short_clips.npz $W/short_snd.npz > $D/sounds_short.txt
$P $D/sounds.py "$L" $W/long_clips.npz $W/long_snd.npz > $D/sounds_long.txt
$P $D/use.py $W/long_clips.npz $W/long_snd.npz > $D/use.txt
$P $D/bank.py "$L" $W/long_clips.npz $W/long_snd.npz $W/bank.npz $W/wavs $D/DEPTH-100-sounds.mp3 > $D/bank.txt
[ "$2" = quick ] && exit
$P $D/elsewhere.py $W/bank.npz whole 1200 $D/elsewhere_list.txt 0 1 > $D/elsewhere_whole.tsv &
$P $D/elsewhere.py $W/bank.npz piece 1200 $D/elsewhere_list.txt 0 1 > $D/elsewhere_piece.tsv; wait
$P $D/elsewhere.py $W/bank.npz whole 300 $D/elsewhere_list_2.txt 0 1 >> $D/elsewhere_whole.tsv &
$P $D/elsewhere.py $W/bank.npz piece 300 $D/elsewhere_list_2.txt 0 1 >> $D/elsewhere_piece.tsv; wait
