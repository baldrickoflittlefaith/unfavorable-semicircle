#!/bin/sh
# queue.sh : the long runs, one at a time; the card is shared, so a run that finds no memory is tried again after half a minute
P="nice python3 -u -W ignore -B"; cd "$(dirname "$0")"; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
go() { for i in $(seq 40); do $P $1 $2 > $WORK/run.log 2>&1 && { cat $WORK/run.log >> $3; return; }; date; tail -1 $WORK/run.log | cut -c1-120; grep -q -i "memory\|CUFFT\|CUDA" $WORK/run.log || return; sleep 30; done; }
for w in back other real; do go other_way.py $w other_way.txt; done
for w in back other real; do go search.py $w search.txt; done
echo finished
