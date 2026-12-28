#!/bin/bash
# The sound clips of the page on HARVEST's soundtrack, cut from the videos as the page prints it. From the project folder:
#   bash analysis/harvest-sound-page/clips.sh HARVEST.webm REDLOC.webm DELOCK.mp4        about 10 seconds
# volume=-8dB only makes them quieter. No other change is made except the speed, where the name says so.
H=$1; R=$2; K=$3; O=analysis/harvest-sound-page; M="-c:a libmp3lame -b:a 128k -ac 1"; f() { nice ffmpeg -nostdin -v error -y "$@"; }
f -ss 0:00:00 -t 22 -i "$H" -vn -af "volume=-8dB" $M $O/0-beginning.mp3
f -ss 1:08:47 -t 5 -i "$H" -vn -af "volume=-8dB" $M $O/0-voice-c.mp3
# the long recording, its seconds 109 to 133
f -ss 2:01:22.1 -t 24 -i "$H" -vn -af "volume=-8dB" $M $O/1-harvest-unchanged.mp3
f -ss 2:01:22.1 -t 24 -i "$H" -vn -af "asetrate=90418,aresample=44100,volume=-8dB" $M $O/1-harvest-2.05-times-as-fast.mp3
f -ss 0:53.67 -t 11.7 -i "$R" -vn -af "volume=-8dB" $M $O/1-redloc-unchanged.mp3
f -ss 0:33.02 -t 7.68 -i "$K" -vn -af "aresample=44100,asetrate=28946,aresample=44100,volume=-8dB" $M $O/1-delock-1.52-times-slower.mp3
# the slowed layer, seconds 102.6 to 122.6 of the second tone recording
f -ss 8:01:28 -t 10 -i "$H" -vn -af "volume=-8dB" $M $O/2-harvest-unchanged.mp3
f -ss 8:01:28 -t 1411.2 -i "$H" -vn -af "asetrate=3111696,aresample=44100,volume=-6dB" $M $O/2-harvest-70.56-times-as-fast.mp3
f -ss 41 -t 20 -i analysis/harvest-bytes/harvest-layer-decoded.mp3 $M $O/2-decoded.mp3
f -ss 5:56:04.5 -t 20 -i "$H" -vn -af "volume=-8dB" $M $O/2-normal-speed-play.mp3
# the middle of the slowed layer
f -ss 5:45:00 -t 600 -i "$H" -vn -af "asetrate=3111696,aresample=44100,volume=-6dB" $M $O/3-middle-70.56-times-as-fast.mp3
