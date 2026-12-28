#!/bin/sh
# Second route of test 3 for the ten pairs above the bar in set (b); run_d.sh stopped at this step (a name used twice in t3_views.py).   PY=... WORK=... sh analysis/rerun-pictures/run_f.sh
. analysis/rerun-pictures/env.sh
$P $R/t3_views.py $WORK/g2b.npz $WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz $WORK/views_b.npz
$P $R/t3_second.py $WORK/views_b.npz "BRING=SN RATE" RAPID=S17 BROAD=S17 "MUL=SN BELT" "HARVEST top right=S17" RIA=REVI "MUL=HARVEST top right" BRING=SECOND "RIA=FOND bands" "EL=HARVEST top left, second" > $R/t3_second_b.txt; date
