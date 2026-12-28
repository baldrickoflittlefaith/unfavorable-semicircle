# bash undo.sh WORK PYTHON : NEO and the three FORMs, reader's path and the sound put back together
export OMP_NUM_THREADS=1; ulimit -v 6000000; H=$(cd "$(dirname "$0")" && pwd); A="$H/../../archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube"
nice $2 -IB $H/undo.py 5160 $1/neo.npz "$A/♐NEO.mp4" 0 449.5
for i in 0 1 2; do nice $2 -IB $H/undo.py 5160 $1/form$i.npz "$A/FORM series/♐FORM $i.mp4" 0 3796; done
