#!/bin/sh
# run_grow.sh GROUPS STRANDS FRAMES AUDIO PUB OUT PYTHON : grow.py over all strands, two processes. Prints to grow-even.txt and grow-odd.txt
export OMP_NUM_THREADS=1; cd "$(dirname "$0")"
nice "$7" -B grow.py "$1" "$2" "$3" "$4" "$5" "$6-even.pkl" "$(seq -s, 2 2 70)" > grow-even.txt 2>&1 &
nice "$7" -B grow.py "$1" "$2" "$3" "$4" "$5" "$6-odd.pkl" "0,$(seq -s, 1 2 69)" > grow-odd.txt 2>&1 &
wait
