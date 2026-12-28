export OPENBLAS_NUM_THREADS=1; for f in LOCK-P5 DELOCK MAX_TEND; do for i in 0 1 2; do nice python3 -I lockspeed.py $1 $i 3 $f 8 160 .0015 & done; wait; done; echo LS DONE
