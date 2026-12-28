#!/bin/sh
# First steps, by hand on 24 December 2026, in this order.   PY=... WORK=... sh analysis/rerun-pictures/run_0.sh   Then run_a.sh, run_c.sh (test 5), run_b.sh, run_d.sh, run_e.sh, run_f.sh.
. analysis/rerun-pictures/env.sh; mkdir -p $WORK/gal
$P -I analysis/speckle/build.py $WORK/pics.npz
$P $R/t1_repeat.py > $R/t1_repeat.txt
$P -I analysis/pictures-study/gallery.py viewer/composites viewer/composites/series sources/community-wiki/docs analysis/layout/tab.npz $WORK/gal
$P $R/t2_inputs.py $WORK/pics.npz $WORK/w_real.npz $WORK/w_made.npz > $R/t2_inputs.txt
$P analysis/weaves/weave.py $WORK/w_real.npz > $R/t2_weave_real.txt; $P $R/t2_judge.py $WORK/w_real.npz $R/t2_weave_real.txt > $R/t2_real.txt
$P $R/t2_small.py $WORK/pics.npz $WORK/w_real.npz > $R/t2_small.txt; $P $R/t2_cullet.py $WORK/w_real.npz > $R/t2_cullet.txt     # after run_a.sh's first line
$P $R/t5_ends.py $WORK/all.npz > $R/t5_ends.txt                                                                              # after run_c.sh
$P $R/t4_report.py $WORK/s4 > $R/t4_report.txt                                                                               # after run_b.sh
