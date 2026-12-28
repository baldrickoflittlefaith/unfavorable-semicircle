#!/bin/sh
# run.sh OUTDIR bestfit1252.txt [WORDLIST] : all steps of analysis/clean-left in order. bestfit1252.txt: unicode.org, Public/MAPPINGS/VENDORS/MICSFT/WindowsBestFit
cd "$(dirname "$0")" || exit 1; PY="${PY:-python3} -W ignore -B"; O=$1; T=$2; export OMP_NUM_THREADS=2; ulimit -v 6000000
nice $PY clock.py > clock.txt; nice $PY places.py > places.txt
nice $PY solve.py "$O/s1.npz" > solve.txt; nice $PY read2.py "$O/s1.npz" "$T" > read2.txt; nice $PY ends.py "$O/s1-held.npz" "$T" > ends.txt
nice $PY odd.py "$T" > odd.txt; nice $PY choose.py "$T" > choose.txt; nice $PY controls.py "$T" "$O" > controls.txt
nice $PY short_read.py > short_read.txt; nice $PY words.py > words.txt; nice $PY held.py > held.txt; nice $PY held0.py $3 > held0.txt
nice $PY figure.py "$O/s1-held.npz" "$T" > table.txt; nice $PY search.py ../side-difference/list.tsv search.tsv
