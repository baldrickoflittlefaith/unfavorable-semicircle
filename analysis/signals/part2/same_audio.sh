#!/bin/zsh
# Which files hold the same compressed soundtrack, byte for byte? zsh same_audio.sh LIST.txt   Prints the MD5 of the audio stream, seconds, name.
for f in ${(f)"$(cat $1)"}; do m=$(nice -n 19 ffmpeg -nostdin -v error -i "$f" -map 0:a:0 -c copy -f md5 - ); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); print -r -- "${m#MD5=}	$d	${f:t}"; done
