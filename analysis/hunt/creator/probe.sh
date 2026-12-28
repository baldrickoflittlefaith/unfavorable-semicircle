#!/bin/bash
# args: listfile out ; one line per file: id|size|mtime|format|streams|tags
while IFS=$'\t' read -r id p; do
 echo "$id|$(stat -c '%s|%Y' "$p")|$(ffprobe -v error -show_entries format=duration,nb_streams,start_time:format_tags:stream=codec_name,profile,width,height,r_frame_rate,nb_frames,duration,bit_rate,sample_rate,channels,pix_fmt:stream_tags -of compact=nk=0:p=0 "$p" 2>&1 | tr '\n' ' ')"
done < "$1" > "$2"
