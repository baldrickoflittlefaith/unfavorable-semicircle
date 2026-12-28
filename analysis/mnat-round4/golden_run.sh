# golden_run.sh SCRATCH PYTHON : step 2 of CHECKS.txt, from this folder; one process. SCRATCH holds golden-source, golden-again and mnat-round4/a
# On 25 December 2026 it was stopped during decide.py A for the MP4; the averaged copies (k = b) were not run.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; S=$1; P="nice $2 -B"; W=$S/mnat-round4
for k in m b; do O=$W/gold.$k; x=; [ $k = b ] && x=both
$P golden_mp4.py $W/a/golden.m.wav $S/golden-source $S/golden-again $O $x > golden_$k-lay.txt; cp $S/golden-again/filter.npz $S/golden-again/filter3.npz $O/
$P ../golden-again/reread.py $O > $O/reread.txt; $P ../golden-again/date.py $O > golden_$k-date.txt; $P ../golden-again/calib3.py $O > golden_$k-calib.txt; mkdir -p $O/d; $P ../golden-date/waves.py $O $O/d > golden_$k-waves.txt
$P ../golden-date/decide.py $O/d B B2 B3 B6 B8 B13 B18 > golden_$k-B.txt; $P ../golden-date/decide.py $O/d A 56 > golden_$k-A.txt; done
