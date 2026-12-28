#!/bin/bash
# Everything here from the start: bash analysis/flash-timing/run.sh WORK PYTHON
# WORK is an empty folder for about 0.7 GB of temporary files; delete it after. PYTHON needs numpy, scipy and matplotlib.
set -e; ulimit -v 4000000; W=${1:?work folder}; PY=${2:?python}; export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=$W
H=$(cd "$(dirname "$0")" && pwd); V=$H/../../one-offs/second-channel; FF="nice ffmpeg -v error -y -threads 1"
$FF -i $V/WINGSET-*.webm -an -fps_mode passthrough -pix_fmt rgb24 -f rawvideo $W/WINGSET.rgb
$FF -i $V/RETIO-*.webm -an -fps_mode passthrough -pix_fmt rgb24 -f rawvideo $W/RETIO.rgb
$FF -i $V/RETIO-*.webm -an -fps_mode passthrough -pix_fmt yuv420p -f rawvideo $W/RETIO.yuv
nice $PY -I $H/pictures.py $W $H > $H/pictures.txt
for v in WINGSET RETIO; do $FF -i $V/$v-*.webm -vn -ac 1 -ar 44100 -f f32le $W/$v.f32; done
nice $PY -I $H/sync.py $W $H > $H/sync.txt
$FF -i $V/LIMIT-lWOQ1qEzM0c.webm -vn -f s16le $W/limit.s16
nice $PY -I $H/limit.py $W $H > $H/limit.txt
nice $PY -I $H/limit_repeat.py $W $H > $H/limit-repeat.txt
nice $PY -I $H/draw.py $H
