#!/bin/sh
# Tests 3 and 4.   PY=... WORK=... sh analysis/rerun-pictures/run_b.sh   (WORK holds pics.npz and gal/gallery.npz)
. analysis/rerun-pictures/env.sh; B=analysis/blends
$P -I $B/7_clip_pictures.py $B/data/clips-EL.npz 70 $WORK/el.png $WORK/EL.npz; $P -I $B/7_clip_pictures.py $B/data/clips-RIA.npz 25 $WORK/ria.png $WORK/RIA.npz; $P -I $B/7_clip_pictures.py $B/data/clips-LEE.npz 128 $WORK/lee.png $WORK/LEE.npz
$P -I $B/6_gallery.py $WORK/gal/gallery.npz findings/season16-straightened.png findings/season17-straightened.png analysis/cab-mul $WORK/g2.npz > $R/t3_inputs.txt; $P $R/t3_inputs.py $WORK/g2.npz $WORK/g2a.npz $WORK/g2b.npz >> $R/t3_inputs.txt
C="$WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz analysis/cab-mul/data/cab_bw.npy analysis/cab-mul/data/meta.npz"
$P -I $B/12_similarity.py $WORK/g2.npz $C $R/t3_repeat.tsv > $R/t3_repeat.txt; cmp $R/t3_repeat.tsv $B/similarity.tsv && echo "all 595 old scores the same" >> $R/t3_repeat.txt
$P -I $B/12_similarity.py $WORK/g2a.npz $C $R/t3_a.tsv > $R/t3_a.txt; $P -I $B/12_similarity.py $WORK/g2b.npz $C $R/t3_b.tsv > $R/t3_b.txt; date
$P $R/t3_luck.py $WORK/g2a.npz $WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz 20 $R/t3_luck_a.tsv > $R/t3_luck_a.txt; date
$P $R/t3_luck.py $WORK/g2b.npz $WORK/EL.npz $WORK/RIA.npz $WORK/LEE.npz 20 $R/t3_luck_b.tsv > $R/t3_luck_b.txt; date
$P $R/t4_inputs.py $WORK/pics.npz $WORK/pics4.npz; mkdir -p $WORK/s4
$P $R/t4_search.py $WORK/pics4.npz $WORK/s4 same DUAL "GOLDEN top right, second"; mkdir -p $WORK/s4d; mv $WORK/s4/same-DUAL.pkl $WORK/s4d/
$P $R/t4_search.py $WORK/pics4.npz $WORK/s4 same FMI,REVI,BRING,GEN,DEPTH,STRAND; date
$P $R/t4_search.py $WORK/pics4.npz $WORK/s4 closed FMI,REVI,BRING,GEN,STRAND; $P $R/t4_search.py $WORK/pics4.npz $WORK/s4 half FMI,REVI,BRING,GEN,STRAND
$P $R/t4_search.py $WORK/pics4.npz $WORK/s4 panel "STRAND @200,STRAND @372,STRAND @383,STRAND @384,STRAND @500"; date
$P $R/t4_small.py $WORK/pics4.npz real > $R/t4_small.txt; date; $P $R/t4_small.py $WORK/pics4.npz control $R/t4_small.txt > $R/t4_small_control.txt; date
