#!/bin/sh
# The old tests again with BROTHER and CLEAN from the corrected arrays.   sh analysis/leaning/run.sh OUT WORK [first step]     (project folder)    OUT=exact, or LEAN=1 ... OUT=lean for the old arrays
# PY: Python with numpy, scipy, numba, Pillow. TORCH: Python with PyTorch and a graphics card. PHOTOS: sklearn/datasets/images. SAMPLES: matplotlib/mpl-data/sample_data. OLD: folder with the work folders of the old tests (drawn-letters, moved-rows, breadth-source, held-pictures, rerun), see their run.sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; O=$1; W=$2; H=analysis/leaning; R="$H/run_on_exact.py $O"; mkdir -p $H/$O $W
r() { n=$1; p=$2; sub=$3; shift 3; [ -n "$STEPS" ] && case " $STEPS " in *" $n "*) ;; *) return;; esac; date "+%H:%M:%S $n" >&2; SUB=${sub:+$H/subs/$sub.py} nice $p -B $R "$@" > $H/$O/$n.txt 2> $W/$n.err || echo "$n FAILED" >&2; }
A=analysis; D=$A/drawn-letters; M=$A/moved-rows; J=$A/jalvinsach-whole; X=$A/shared-sources
r scan "$TORCH" "" $D/scan.py $W; r line "$TORCH" "" $D/line.py $W; r candidates "$PY" "" $D/candidates.py; r read "$TORCH" "" $D/read.py $W; r tilt "$TORCH" "" $D/tilt.py $W; r words "$TORCH" "" $D/words.py $W
export ONLY=BROTHER,CLEAN,RAPID
r all "$PY" moved $M/all.py $W; r parity "$PY" moved $M/parity.py; r list "$PY" moved $M/list.py; r list_check "$PY" moved $M/list.py check
unset ONLY; r slant "$PY" slant $M/slant.py; r table "$PY" "" $M/table.py $W
export ONLY=BROTHER,CLEAN; r row1 "$PY" row1 $J/row1.py; r elsewhere "$PY" elsewhere $J/elsewhere.py; r elsewhere2 "$PY" "" $J/elsewhere2.py; unset ONLY; r compare "$PY" compare $J/compare.py $PHOTOS $SAMPLES all
export ONLY=BROTHER,CLEAN; r copies "$PY" "" $A/mnat-round3/copies.py BROTHER CLEAN; r copies_wide "$PY" "" $A/mnat-round3/copies_wide.py BROTHER CLEAN; r held "$PY" "" $A/held-pictures/search.py; r late "$TORCH" "" $A/breadth-source/late.py $OLD/breadth-source; unset ONLY
r search_a "$TORCH" search_a $X/search_a.py $PHOTOS; r search_b "$TORCH" search_b $X/search_b.py $PHOTOS; r corrected_new "$PY" "" $X/corrected.py; [ -z "$STEPS" ] && nice $PY -B $H/merge.py $O > $H/$O/merge.txt && r corrected "$PY" "" $X/corrected.py
r for_speckle "$PY" "" $X/for_speckle.py $W/c.npz; gcc -O3 -shared -fPIC -o $W/hits.so $A/speckle/hits.c; r scattered "$PY" speckle $A/speckle/pairs.py $W/c.npz $W/hits.so $X/scattered.tsv
r t3_laid "$PY" pairs_laid $A/rerun-shapes/t3_pairs.py laid; r t3_lists "$PY" pairs_lists $A/rerun-shapes/t3_pairs.py lists; r t3_five "$PY" pairs_five $A/rerun-shapes/t3_five.py
r t3_again "$PY" pairs_again $A/rerun-shapes/t3_again.py; export ONLY=BROTHER,CLEAN; r numbered "$PY" numbered $A/numbered-files/pictures.py; unset ONLY
B=$A/blends; C="$OLD/rerun/EL.npz $OLD/rerun/RIA.npz $OLD/rerun/LEE.npz $A/cab-mul/data/cab_bw.npy $A/cab-mul/data/meta.npz"
r t3_inputs "$PY" "" $A/rerun-pictures/t3_inputs.py $OLD/rerun/g2.npz $W/g2a.npz $W/g2b.npz; r t3_b "$PY" "" $B/12_similarity.py $W/g2b.npz $C $A/rerun-pictures/t3_b.tsv
r golden "$PY" golden $A/golden-strip/search.py real 0 1; r flags "$TORCH" flags $A/flags/pictures.py
# brother-lock: copy analysis/families/brother-lock to a work folder, put brother-exact.npy (as uint8) into work/pics.npz as BROTHER, run search.py main for the pairs with BROTHER, then judge.py > exact/brother-lock.txt
