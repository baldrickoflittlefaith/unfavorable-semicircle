#!/bin/sh
# Test 2 on the made pictures, then test 1.   PY=... WORK=... sh analysis/rerun-pictures/run_a.sh
. analysis/rerun-pictures/env.sh
$P analysis/weaves/weave.py $WORK/w_made.npz > $R/t2_weave_made.txt; $P $R/t2_judge.py $WORK/w_made.npz $R/t2_weave_made.txt > $R/t2_made.txt; date
$P $R/t1_dither.py closed real > $R/t1_closed_real.txt; date
$P $R/t1_dither.py gaps real > $R/t1_gaps_real.txt; date
$P $R/t1_dither.py closed made > $R/t1_closed_made.txt; date
$P $R/t1_dither.py gaps made > $R/t1_gaps_made.txt; date
$P $R/t1_dither.py closed shuffled > $R/t1_closed_shuffled.txt; $P $R/t1_dither.py gaps shuffled > $R/t1_gaps_shuffled.txt; date
