# bash run.sh EMPTYFOLDER UNSTRETCHED PYTHON      EMPTYFOLDER = big temporary files (about 100 MB), UNSTRETCHED = the work folder of analysis/unstretched/run.sh (form0.npy ... and the ordinary tunes), PYTHON needs numpy, scipy, matplotlib. Also ffmpeg.
# Written after the work was done, step by step: not run from start to finish. About two hours (an estimate), two processes, under 6 GB each.
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; ulimit -v 6000000; W=$1; U=$2; PY=$3; cd "$(dirname "$0")"; p(){ nice "$PY" -B "$@"; }; L=../depth-elsewhere/list.tsv
printf '%s\n' 8f9439bb ff765913 0ab8597b d23dbbbe f47ccf3f caf5ccfe a77b5c54 5e1085c4 06c77a84 425f50ca d66ea459 d7eb3980 fa8ce465 58d1586a 6c5ca3fd > $W/s15ids.txt      # season 15 clips identified as files
p knowns.py $W $U; p measure.py $W/known.tsv $W/m 0 2 & p measure.py $W/known.tsv $W/m 1 2; wait; p threshold.py $W > threshold.txt; p threshold.py $W .3 .1 > known.txt
p measure.py $L $W/all 0 2 & p measure.py $L $W/all 1 2; wait; p survey.py $W/all $L > survey.txt; p speeds.py $W/all > speeds.txt
p realfiles.py $W; p measure.py $W/real.tsv $W/r 0 1; p detect.py $W > detect.txt
"$PY" -B -c "import sys;from measure import blocks;import numpy as np;np.save(sys.argv[1]+'/crimp.npy',np.concatenate([a for _,_,a in blocks('one-offs/second-channel/♐CRIMP-Oh5MZWl2S8o.webm',1)],1))" $W
p draw.py $W $U $W/draw.png > draw.txt; p compare.py $W $U > compare.txt; p pairs.py $W > pairs.txt; p figure.py $W $U figure.png; p lead_check.py $W > lead_check.txt
