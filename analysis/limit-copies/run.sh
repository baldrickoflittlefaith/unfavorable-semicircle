#!/bin/bash
# Everything here from the start: bash analysis/limit-copies/run.sh WORK PYTHON
# WORK is an empty folder for about 1.8 GB of temporary files; delete it after. PYTHON needs numpy and scipy.
set -e; ulimit -v 6000000; W=${1:?work folder}; PY=${2:?python}; export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
H=$(cd "$(dirname "$0")" && pwd); S=$H/../../one-offs/second-channel/LIMIT-lWOQ1qEzM0c
for e in webm mp4; do nice ffmpeg -nostdin -v error -y -threads 1 -i $S.$e -vn -f f32le -ac 2 $W/$e.f32; done
nice $PY -I $H/cut.py $W > $H/cut.txt; rm $W/webm.f32 $W/mp4.f32
for s in look changes addition control; do nice $PY -I $H/$s.py $W > $H/$s.txt; done
