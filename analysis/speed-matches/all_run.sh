# The second test, in the order it was run.  bash all_run.sh WORK PY_TORCH PY_PLOT     WORK needs 10 GB; about 5 hours with a graphics card.
# Put together afterwards from the steps as run; not run from start to finish.
set -e; B="${1:?}"; export SPEED="$B/own"; T="${2:?}"; M="${3:?}"; cd "$(dirname "$0")"; R="$B/run"; mkdir -p "$SPEED"; mkdir -p "$R"
nice $T -B all_prep.py ../side-difference/list.tsv "$SPEED"              # sounds, own copy
nice $T -B all_controls.py                                               # our slowed and mixed controls
for p in short mid low; do
  a=""; [ $p = short ] && a="1200 1200"
  nice $T -B all_search.py $p "$R/$p.npz" $a; nice $T -B all_rank.py "$R/$p.npz" "$R/$p.leads" 60 > "$R/$p.rank"
  nice $T -B all_check.py "$R/$p.leads" "$R/$p.checked"
done
nice $T -B all_free.py "$R/short.leads" "$R/short.free"; nice $T -B all_free.py "$R/mid.leads" "$R/mid.free"
nice $T -B all_hits.py "$R/hits.tsv"; $T -B all_hits_tally.py "$R/hits.tsv" > hits.txt
ONLY="stabilitory-newing-B,RATE.webm" NT=12 CAP=1500 nice $T -B all_hits.py "$R/group.tsv"; $T -B all_hits_tally.py "$R/group.tsv" > hits_group.txt
$T -B all_tally.py "$R" > controls.txt
nice $T -B all_second.py > second.txt; nice $M -B all_samples.py         # shared-samples.png and its MP3s; rate-brother16.png: all_figure.py
