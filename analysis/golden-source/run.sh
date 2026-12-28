# run.sh PYTHON WORK : the steps in order. WORK is an empty folder (about 0.8 GB). About 75 minutes. Written afterwards; run once from an empty folder on 24 December 2026, with the same decode, matches and sentence.
set -e; cd "$(dirname "$0")"; P="$1 -B"; W="$2"; export OPENBLAS_NUM_THREADS=1
$P decode.py $W > decode.txt; $P phase.py $W > phase.txt; $P track.py $W > track.txt; $P matches.py $W > matches.txt
$P undo.py $W > undo.txt; $P rate.py $W 172.8 173.6 200 > rate.txt; $P events.py $W > events.txt
$P rule_control.py $W > rule_control.txt; $P undo2.py $W > undo2.txt
$P names.py $W > names_first.txt     # first run on 36 of the 127 runs only
$P calib.py $W > calib.txt; $P final.py $W > final.txt
$P heads.py $W > heads.txt; $P sources.py $W > sources.txt; $P sentence.py $W > sentence.txt; $P wrong_rate.py $W > wrong_rate.txt; $P times.py $W > "$W/times.txt"
$P figure.py $W golden-event-log.png
# read.py, read2.py, read3.py: earlier readers, kept for the record
