# DIAGONAL's threes, from the project folder: WORK=empty folder with 1.5 GB free, PY=python with numpy, scipy, matplotlib (SLIM's loader also torch):  WORK=... PY=... sh analysis/diagonal-shape/run.sh
set -e; export WORK; PY=${PY:-python3}; D=analysis/diagonal-shape; V="one-offs/second-channel/♐DIAGONAL-9m3XuGbURi4.webm"
nice ffmpeg -nostdin -v error -y -i "$V" -an -fps_mode passthrough -f rawvideo -pix_fmt yuv420p "$WORK/v.yuv"
ffprobe -v error -select_streams v -show_entries packet=size,flags,pts_time -of csv=p=0 "$V" > "$WORK/packets.csv"
PY=$PY sh $D/held.sh; nice $PY -B $D/held.py > $D/held.txt; nice $PY -B $D/held_dots.py make > $D/held_dots.txt; nice $PY -B $D/held_dots.py >> $D/held_dots.txt
for s in edges held_edges near long corners closed rest slim_fan; do nice $PY -B $D/$s.py > $D/$s.txt; done
nice $PY -B $D/figure.py
