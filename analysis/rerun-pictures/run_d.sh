#!/bin/sh
# Second route of test 3, and set (b) again.   PY=... WORK=... sh analysis/rerun-pictures/run_d.sh
. analysis/rerun-pictures/env.sh
$P $R/t3_second.py $WORK/g2a.npz BROAD=S17 RAPID=S17 FEND-3=FMI > $R/t3_second_a.txt
$P $R/t3_luck.py $WORK/g2b.npz $WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz 20 $R/t3_luck_b.tsv > $R/t3_luck_b.txt; date
$P $R/t3_views.py $WORK/g2b.npz $WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz $WORK/views_b.npz
$P $R/t3_second.py $WORK/views_b.npz "BRING=SN RATE" RAPID=S17 BROAD=S17 "MUL=SN BELT" "HARVEST top right=S17" RIA=REVI "MUL=HARVEST top right" BRING=SECOND > $R/t3_second_b.txt; date
