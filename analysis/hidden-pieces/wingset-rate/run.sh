# run.sh : everything, at most 3 processes, one thread each
cd "$(dirname "$0")"; export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1;
PY="nice python3 -B"
$PY make.py > make.txt 2> make.err
for i in 0 1 2; do $PY rate.py $i 3 > rate-$i.jsonl 2> rate-$i.err & done; wait
$PY layer.py > layer.txt 2> layer.err
$PY judge.py > judge.txt 2> judge.err
echo finished
# afterward, described only: $PY after.py > after.txt 2> after.err ; before all: $PY smoke.py > smoke.txt (first form of lib.py), $PY mem.py 142, $PY mem.py 395
