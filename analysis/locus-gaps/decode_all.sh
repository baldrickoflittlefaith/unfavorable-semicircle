#!/bin/sh
# sh analysis/locus-gaps/decode_all.sh FOLDER_WITH_THE_RAR'S_MP4S OUT_FOLDER   (two at a time)
A=archive-org/unfavorablesemicircle_201912/youtube2; M=$1; O=$2; H=$(dirname "$0")
{ for f in "$A"/*LOCUS*.webm "$A"/*DUAL*.webm "$A"/*DUAL*.mp4 "$A"/*FEND*.webm "$A"/*BREADTH*.webm one-offs/second-channel/*STEM*.webm; do b=$(basename "$f" | sed 's/^♐//; s/ /-/; s/^\([A-Z]*-*[0-9]*\)-.*\.\(.*\)$/\1.\2/'); printf '%s\0%s\0' "$f" "$O/$b.npz"; done
  for f in "$M"/*.mp4; do b=$(basename "$f" .mp4 | sed 's/^♐//; s/ /-/'); printf '%s\0%s\0' "$f" "$O/$b.rar.npz"; done; } | xargs -0 -n 2 -P 2 nice python3 -I "$H/decode.py"
