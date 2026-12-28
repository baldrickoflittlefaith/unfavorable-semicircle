# sh run.sh EMPTYFOLDER    repeats everything; about 10 minutes, one program at a time, under 2 GB each (about 40 MB used)
set -e
H=$(cd "$(dirname "$0")"; pwd); cp "$H"/*.py "$H"/*.c "$1"; cd "$1"; mkdir -p results; ulimit -v 2000000; export OPENBLAS_NUM_THREADS=1
G="gcc -Ofast -march=native -shared -fPIC"; gcc -O3 -march=native -shared -fPIC ref.c -o ref.so -lm; $G joint.c -o libjoint.so -lm; $G joint3.c -o libjoint3.so -lm
python3 prep.py; python3 refine.py > refine.txt
python3 t2.py caf5ccfe 2e6 > t2.txt      # step directions of the top regions, long fits
python3 t3.py > t3.txt                   # noise measured from what is left, final levels -> t3.npz
python3 t5.py > t5.txt                   # d7eb3980 above its corner mark, offset left free -> t5.npz
python3 accuracy.py > accuracy.txt; python3 checks.py > checks.txt
python3 raw2.py > raw2.txt; python3 raw3.py > raw3.txt; python3 raw4.py > raw4.txt; python3 sheets.py
# not part of the result: t7.py N (corner mark, fails), t10.py / t12.py 06c77a84 122 900 (third picture, no winner)
