# In the order used, from the project folder.  bash analysis/relock-inside/run.sh WORK PYTHON     (numpy, scipy, matplotlib, torch on the processor; about 1.5 hours)
# Put together afterwards from the steps as run; not run from start to finish.
set -e; W="${1:?}"; Y="nice ${2:?} -B"; A=analysis/relock-inside; export OMP_NUM_THREADS=1; mkdir -p "$W"; cp one-offs/second-channel/RELOCK*.webm "$W/R.webm"
$Y $A/edges.py "$W/R.webm" > $A/edges.txt
$Y $A/across.py controls "$W" "$W/R.webm" > $A/across-controls.txt; $Y $A/across.py relock "$W" "$W/R.webm" > $A/across.txt
$Y $A/mix.py "$W" "$W/R.webm" > $A/mix.txt; $Y $A/jump.py "$W" "$W/R.webm" > $A/jump.txt
$Y $A/restore.py "$W" "$W/R.webm" > $A/restore.txt; $Y $A/rule.py "$W" > $A/rule.txt; $Y $A/longer.py "$W" "$W/R.webm" > $A/longer.txt; $Y $A/tone.py "$W" "$W/R.webm" > $A/tone.txt
$Y $A/selfmatch.py "$W" > $A/selfmatch.txt; $Y $A/return.py "$W" "$W/R.webm" > $A/return.txt; $Y $A/table.py "$W" "$W/R.webm" > $A/table.txt
$Y $A/others.py > $A/others.tsv
$Y $A/speed_prep.py "$W" > $A/speed_prep.txt; export SPEED="$W/own" DEV=cpu; P=analysis/speed-matches/all_search.py
$Y $P mid "$W/mid.npz" 1e9 1e9 RESTORED,RAW,resDELOCK,resRETIO,resLOCK,cutDELOCK,cutRETIO,cutLOCK,638dfa2d,ce4089ca,cd92ddab,d747a3b6 > "$W/mid.log"; $Y $A/speed_judge.py "$W" > $A/speed.txt
$Y $A/redelock.py "$W" > $A/redelock.txt; $Y $P mid "$W/mid2.npz" 1e9 1e9 resDELOCK
$Y $A/edge-of-pitch.py "$W" > $A/edge-of-pitch.txt
$Y $A/figure.py "$W" "$W/R.webm"
