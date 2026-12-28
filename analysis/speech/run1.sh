export OPENBLAS_NUM_THREADS=1; for i in 0 1 2; do nice python3 -I long.py $1 $i 3 & done; wait; echo LONG DONE
for i in 0 1 2; do nice python3 -I clipspeed.py $1 $i 3 & done; wait; echo CS DONE
