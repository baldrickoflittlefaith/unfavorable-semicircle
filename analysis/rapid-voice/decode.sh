# bash analysis/rapid-voice/decode.sh WORK RARFOLDER : the sounds of RAPID (both copies) and CREM, all channels kept, 44,100 a second, 32-bit (from the project folder)
W=$1; R=$2; o=one-offs/second-channel
d(){ nice ffmpeg -nostdin -v error -y -i "$1" -map 0:a:0 -t 60 -ar 44100 -f f32le "$W/$2.f32" </dev/null; }
d $o/♐RAPID-kvNPLt9dp_8.webm rapid-webm; d "$R/♐RAPID.mp4" rapid-mp4; d $o/CREM-XCDr5WjuMbw.webm crem
