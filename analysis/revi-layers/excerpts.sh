# bash excerpts.sh (from the project folder) : 0:18 to 0:30 as MP3, 12 dB quieter (the sound is overloaded)
D=analysis/revi-layers; S=sources/web-finds/youtube-reuploads/UY7M225eQ8A.mp4; e(){ nice ffmpeg -v error -nostdin -y -ss $1 -t 12 -i "$2" -map 0:a:0 -af "$3volume=-12dB" -map_metadata -1 -c:a libmp3lame -b:a 128k $D/$4.mp3; }
e 18 viewer/mp4/one-offs/revi.mp4 "" one-channel-file-0m18
e 18.036 $S "pan=mono|c0=c0," left-0m18; e 18.036 $S "pan=mono|c0=c1," right-0m18; e 18.036 $S "" stereo-copy-0m18
