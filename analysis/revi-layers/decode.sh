# bash decode.sh WORK : soundtracks as 32-bit floating point at their own rate (from the project folder)
W=$1; mkdir -p $W; b="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐REVI.mp4"
d(){ nice ffmpeg -v error -nostdin -y -i "$1" -map 0:a:0 $3 $4 -f f32le $W/$2.f32; }
d viewer/mp4/one-offs/revi.mp4 revi_viewer; d "$b" revi
for n in "RESET STRANGE YD" "BROTHER 3"; do f=$(find one-offs/second-channel archive-org/unfavorablesemicircle_201912/youtube2 -name "*$(echo $n | tr " " "?")-*" -size +1k 2>/dev/null | sort | head -1); echo "$n: ${f##*/}"; ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels,duration:format=duration -of csv=p=0 "$f"; k=$(echo $n | tr 'A-Z ' 'a-z_'); for c in 0 1; do d "$f" ${k}_$c -af "pan=mono|c0=c$c"; done; done
cmp $W/revi.f32 $W/revi_viewer.f32 && echo "REVI: both copies decode to the same samples"
