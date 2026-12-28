#!/bin/sh
# run.sh W PY DOOM3.exe HEARTHSTONE.exe LIST : from the project folder. Written afterwards; not run from start to finish.
# W: work folder with lock.f32 (ffmpeg -i LOCK -map 0:a -f f32le lock.f32). PY: python with numpy, scipy, numba, soundfile. LIST: tag, bytes, SHA-256, path by line. About one and a half hours for 8.9 billion bytes.
D=analysis/lock-silences; W=$1; PY="nice $2 -I -B"
gcc -O2 -shared -fPIC -o $W/seq.so $D/seq.c -lgsm -lm; gcc -O3 -march=native -shared -fPIC -o $W/place.so $D/place.c -lm
$PY $D/fill.py $3 > $D/fill.txt; $PY $D/zero.py $W/seq.so $W $3 $4 > $D/zero.txt; $PY $D/tally.py $D/zero.txt > $D/tally.txt
$PY $D/controls.py $W $3 $4 > $D/controls.txt
$PY $D/search.py $W $5 1 > $W/results.jsonl; $PY $D/report.py $W > $D/search.txt; $PY $D/kinds.py $W $5 > $D/kinds.txt; $PY $D/start.py $5 > $D/start.txt
$PY $D/thirteen.py $W > $D/thirteen.txt; $PY $D/opus13.py $W > $D/opus13.txt
