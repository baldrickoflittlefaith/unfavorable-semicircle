export OPENBLAS_NUM_THREADS=1; until grep -q "CS DONE" run1.log; do sleep 3; done
for i in 0 1 2; do nice python3 -I shortspeed.py $1 $i 3 & done; wait; echo SS DONE
bash run2.sh $1
for i in 0 1 2; do nice python3 -I factor.py $1 $i 3 & done; wait; echo F DONE
