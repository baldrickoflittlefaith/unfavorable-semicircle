# run.sh PYTHON OLD OUT : the steps in order. OLD: the work folder of analysis/golden-source/run.sh (low.npy, ph.npy, src_*, f_*), only read. OUT: an empty folder (0.6 GB). About 100 minutes, one process.
# Put together afterwards from the single commands; NOT run once from an empty folder. calib2.py ran on new_*, the first structure.py and place.py too (results in CHECKS.txt); their .txt here are from fit_*.
set -e; cd "$(dirname "$0")"; P="nice $1 -B"; I="$2"; O="$3"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for d in -0.0010 -0.0003 +0.0003 +0.0010 +0.0030; do $P redo.py $I $O w$d $d 00828 00552 05980 05736 07272 03862; done
$P redo.py $I $O new 0; $P calib2.py $O > calib2.txt; $P reread.py $O > $O/reread.txt; $P compare.py $I $O > compare.txt
$P structure.py $O > structure.txt; $P place.py $O > place.txt; $P date.py $O > date.txt; $P calib3.py $O > calib3.txt; $P meanwave.py $O > meanwave.txt
$P sources4.py $O > sources4.txt; $P cortana.py $O > cortana.txt; $P date.py $O made > made.txt; $P yearsim.py $O > yearsim.txt; $P bias.py $O > bias.txt
$P finish.py $O > finish.txt; $P onelog.py $O > onelog.txt; $P played.py $O > played.txt
