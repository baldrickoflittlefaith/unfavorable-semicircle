export OPENBLAS_NUM_THREADS=1
for i in 0 1; do nice python3 -I lockspeed.py $1 $i 2 LOCK-P5 20 160 .002 & done; nice python3 -I shortspeed.py $1 0 1 & wait; echo R4 DONE
