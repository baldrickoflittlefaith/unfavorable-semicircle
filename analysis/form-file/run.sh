# bash run.sh FOLDER_WITH_FORMn.npy EMPTYFOLDER PYTHON     Everything in order (about 20 minutes). PYTHON needs numpy, scipy, pillow; also ffmpeg. Written after the work: not run from start to finish. The restored sounds come from ../unstretched/run.sh.
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; ulimit -v 6000000; F=$1/form2.npy; T=$2; p(){ nice "$PY" -B "$@"; }; PY=$3; cd "$(dirname "$0")"
p chain.py $F $T/all46.png > chain.txt; p chain_fit.py $F > chain_fit.txt; p sections.py $1 > sections.txt; p sets.py $F > sets.txt; p count.py $F > count.txt; p header.py $1 > header.txt
p means.py $F $T > means.txt; p controls.py $F $T controls.png > controls.txt; p rings.py $F > rings.txt; p seam.py $F > seam.txt; p figures.py $F $T > figures.txt
