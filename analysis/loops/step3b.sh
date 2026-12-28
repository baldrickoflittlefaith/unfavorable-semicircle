# LOOPS=workfolder HE=workfolder with f/ of analysis/harvest-elsewhere/prep.py; bash analysis/loops/step3b.sh TORCHPYTHON PYTHON     the 401 shorter soundtracks at normal speed, then the search by loudness (3c)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; L=$LOOPS
(ulimit -v 4000000; nice $2 -B analysis/loops/prep.py $L/short.tsv; nice $2 -B analysis/harvest-elsewhere/prep.py $L/ctl3.tsv 0 1)
ulimit -v 24000000; nice $1 -B analysis/loops/passage.py $L/loop.f32 short.tsv $L/ps_short.tsv A1,B1,SA1,SB1
nice $1 -B analysis/loops/loudness.py $L/loop.f32 $L/all3c.tsv $L/loud.tsv
