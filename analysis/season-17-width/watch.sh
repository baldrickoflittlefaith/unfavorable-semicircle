#!/bin/sh
# watch.sh 'provisional|verdict (26|everything' : ends when that part of the queue is done, or when no run has ended for 20 minutes
while :; do sleep 60; o=$(python3 analysis/season-17-width/progress.py 20); echo "$o" | grep -F "$1" | grep -q ': 0 left' && { echo DONE; echo "$o"; exit; }
[ -z "$(find work/season-17-width/all -name '*.npz' -mmin -20 | head -1)" ] && { echo STALLED; echo "$o"; tail -n 3 work/season-17-width/log-*.txt; exit; }; done
