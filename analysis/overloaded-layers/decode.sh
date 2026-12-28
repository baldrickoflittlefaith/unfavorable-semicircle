# bash decode.sh WORK : the soundtracks as 16-bit values at 44,100 a second (from the project folder)
W=$1; o=one-offs/second-channel; a=archive-org/unfavorablesemicircle_201912/youtube2
d(){ [ -s $W/$2.s16 ] || nice ffmpeg -v error -nostdin -i "$1" -map 0:a:0 $3 $4 -ar 44100 -f s16le $W/$2.s16; }
d $o/JALVINSACH-H1YIGZS9Ozs.webm jalv; d $o/♐RAPID-kvNPLt9dp_8.webm rapid; d $o/♐FOLD-C2a46R3xjVQ.webm fold; d $o/♐HARVEST-Zi0Xvn2AeFc.webm harvest
for s in 0 1; do d "$a/♐DUAL 0-cmcweRQdj1w.webm" dual0_$s -af "pan=mono|c0=c$s"; d "$a/♐DUAL 9-LRdFLCk-_d0.webm" dual9_$s -af "pan=mono|c0=c$s"; done
