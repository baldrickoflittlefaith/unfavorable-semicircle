# Our own test video: each three of DIAGONAL as one held colour, encoded with VP8 at the video's own bit rate and at half. WORK = temporary folder with v.yuv in it.
set -e; PY=${PY:-python3}
$PY -B analysis/diagonal-shape/held.py make
B=$(awk -F, '{s+=$2} END {printf "%d", s*8/1470}' "$WORK/packets.csv"); echo "video's own bit rate, pictures only: $B a second"
for r in 1 2; do for p in 1 2; do
nice ffmpeg -nostdin -v error -y -threads 1 -f rawvideo -pix_fmt yuv420p -s 50x50 -r 30 -i "$WORK/held.yuv" -c:v libvpx -b:v $((B/r)) -auto-alt-ref 1 -lag-in-frames 25 -g 128 -pass $p -passlogfile "$WORK/held$r" "$WORK/held$r.webm"; done
nice ffmpeg -nostdin -v error -y -i "$WORK/held$r.webm" -f rawvideo -pix_fmt yuv420p "$WORK/held$r.yuv"; ls -l "$WORK/held$r.webm" | awk '{print "size", $5}'; done
