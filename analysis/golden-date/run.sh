# run.sh PYTHON IN OUT : IN is the work folder of analysis/golden-again/run.sh (fit_*.npz, dates.npz, filter3.npz; only read), OUT an empty folder. About 12 minutes, one process.
# Put together afterwards from the single commands; not run once as a whole.
set -e; D="$(cd "$(dirname "$0")"; pwd)"; P="nice $1 -B"; I="$2"; O="$3"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$P $D/waves.py $I $O > $D/waves.txt; $P $D/cut.py $O > $D/cut.txt; $P $D/fold.py $O > $D/fold.txt; $P $D/sim.py $O 56 > $D/sim.txt
$P $D/decide.py $O A 56 64 8 > $D/methodA.txt; $P $D/decide.py $O B > $D/methodB.txt; $P $D/order.py $O > $D/order.txt; $P $D/diag.py $O > $D/diag.txt; $P $D/table.py $O > $D/table.txt
