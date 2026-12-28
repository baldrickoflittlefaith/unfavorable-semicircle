# bash run.sh PYTHON TMP : everything again, in this folder. PYTHON needs numpy, scipy, matplotlib; TMP is an empty folder. About two hours, mostly decoding.
# The videos are read from the paths in ../videos.csv.
PY="nice $1 -B"; S=$2; export OMP_NUM_THREADS=1; set -e
$PY rows.py ../videos.csv $S/rows.npz $S/brill.txt
$PY average.py $S/brill.npz $S/brill.txt 2
$PY sample.py - $S/brill.txt $S/sample.npz 2000
$PY -c "import numpy as np; num=np.load('$S/rows.npz')['num']; k=np.flatnonzero(num>21001); m=np.load('$S/brill.npz')['m']; np.savez('$S/late.npz',m=m[k]); np.savez('$S/sampleavg.npz',m=m[np.load('$S/sample.npz')['pick']]); F=open('$S/brill.txt').read().split('\n'); open('$S/late.txt','w').writelines(F[i]+'\n' for i in k)"
$PY sample.py - $S/late.txt $S/lsample.npz 1500
# simulated sets, first part of the series (coder fitted to the shades) and later part
export SECOND=:trellis=0:deadzone-intra=32:deadzone-inter=32
s() { $PY simulate.py $S/sampleavg.npz $S/sample.npz $1 $S/sim-$2.npz $3 $4; }
for r in rgb grey pure hsv; do s $r $r 10 7; done; s rgb rgb-9to11 9-11 8; s rgb rgb-poisson poisson 9; s rgb:16:235 rgb16to235 10 10; s rgb:32:255 rgb32to255 10 11; s rgb:0:223 rgb0to223 10 12; s half rgbhalf 10 13
$PY allsteps.py $S/brill.npz $S/sample.npz $S/all.npz; $PY simulate.py $S/brill.npz $S/all.npz rgb $S/simall.npz 10 77
bash late.sh $1 $S
$PY allsteps.py $S/late.npz $S/lsample.npz $S/lall.npz; PROFILE=main CAP=23 SECOND= $PY simulate.py $S/late.npz $S/lall.npz rgb $S/lateall.npz 10 78
$PY -c "import numpy as np; num=np.load('$S/rows.npz')['num']; A=np.load('$S/simall.npz')['m']; A[num>21001]=np.load('$S/lateall.npz')['m']; np.savez('$S/simfull.npz',m=A)"
# results
$PY bands.py $S/sample.npz $S/sampleavg.npz $S/sim-rgb.npz > bands.txt; $PY shrink.py $S/sim-rgb.npz > shrink.txt
$PY number.py $S/brill.npz $S/sample.npz $S/sim-*.npz > number.txt; $PY number.py $S/late.npz $S/lsample.npz $S/late-*.npz > number-late.txt
for f in colours dark; do $PY $f.py $S/brill.npz $S/sim-*.npz > $f.txt; $PY $f.py $S/late.npz $S/late-*.npz > $f-late.txt; done
$PY bybg.py $S/brill.npz $S/sim-rgb.npz > bybg.txt; $PY bybg.py $S/late.npz $S/late-rgb.npz > bybg-late.txt; $PY ten.py $S/late.npz > ten.txt
$PY drift.py $S/brill.npz $S/rows.npz $S/brill.txt > drift.txt
$PY links.py $S/brill.npz $S/rows.npz > links.txt; $PY links.py $S/simfull.npz $S/rows.npz > links-simulated.txt
$PY groups.py $S/brill.npz $S/rows.npz > groups.txt; $PY groups.py $S/simfull.npz $S/rows.npz > groups-simulated.txt; $PY groups.py $S/brill.npz $S/rows.npz signal ABCDE > signal.txt
$PY leaks.py $S/brill.npz $S/rows.npz > leaks.txt; (for x in "brill.npz $S/rows.npz" "brill.npz $S/rows.npz strong" "simfull.npz $S/rows.npz"; do $PY pairs2.py $S/$x; done) > pairs2.txt
$PY check_tests.py $S/sampleavg.npz $S/rows.npz $S > check_tests.txt; $PY others.py ../.. $S > others.txt
$PY figure.py $S/late.npz $S/late-rgb.npz $S/late-grey.npz $S/late-rgb-9to11.npz dots.png $S/brill.npz
