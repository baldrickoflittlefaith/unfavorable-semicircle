#!/bin/sh
# Which saved versions are here, and what is in the first archive's list. sh analysis/locus-gaps/probe.sh > analysis/locus-gaps/results/probe.txt
D=archive-org/unfavorablesemicircle_201912/youtube2
for f in "$D"/*LOCUS*.webm "$D"/*DUAL*  "$D"/*BREADTH* one-offs/second-channel/*STEM*; do
 echo "$(basename "$f") | $(ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,sample_rate,channels -show_entries format=duration,size -of csv=p=0 "$f" | tr '\n' ' ')"; done
