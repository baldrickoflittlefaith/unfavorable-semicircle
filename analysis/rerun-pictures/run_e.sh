#!/bin/sh
# Test 4, control at STRAND's size.   PY=... WORK=... sh analysis/rerun-pictures/run_e.sh
. analysis/rerun-pictures/env.sh; mkdir -p $WORK/s4c
$P $R/t4_strand_control.py inputs $WORK/pics4.npz $WORK/cuts.npz
$P $R/t4_search.py $WORK/cuts.npz $WORK/s4c same CUT0,CUT1,CUT2,CUT3,CUT4,CUT5,CUT6,CUT7,CUT8,CUT9,CUT10,CUT11 "GOLDEN top right, second"
$P $R/t4_strand_control.py judge $WORK/s4c > $R/t4_strand_control.txt; rm $WORK/cuts.npz
