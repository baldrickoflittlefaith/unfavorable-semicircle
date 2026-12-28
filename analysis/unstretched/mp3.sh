# bash mp3.sh WORK : the restored sounds as MP3, peaks at -12 dB (they are loud all the way through)
H=$(cd "$(dirname "$0")" && pwd); cut(){ ffmpeg -nostdin -v error -y -ss $2 -t $3 -i $1/$4.flac -map_metadata -1 -af "volume=$6dB" $7 "$H/$5.mp3"; }
gain(){ ffmpeg -nostdin -ss $2 -t $3 -i $1/$4.flac -af volumedetect -f null - 2>&1 | awk '/max_volume/{print -12.5-$5}'; }
one(){ cut $1 $2 $3 $4 $5 $(gain $1 $2 $3 $4) "$6"; }
one $1 0 31 neo neo-restored-whole "-b:a 192k"
one $1 0 60 form0 form0-restored-first-minute "-b:a 112k"; one $1 90 60 form0 form0-restored-from-1m30 "-b:a 112k"; one $1 770 60 form1 form1-restored-from-12m50 "-b:a 112k"
one $1 80 60 form2 form2-restored-from-1m20 "-b:a 112k"; one $1 450 60 form2 form2-restored-from-7m30-the-pictures "-b:a 112k"
for i in 0 1 2; do one $1 0 900 form$i form$i-restored-whole-low-quality "-ar 11025 -b:a 8k"; done
