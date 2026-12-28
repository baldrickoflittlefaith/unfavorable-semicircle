#!/bin/sh
# keep.sh K : keeps worker K going. A worker stops after its run when S2_TMP/version.txt changes, and begins again here with the new code. S2_TMP/stop ends all.
while [ ! -e $S2_TMP/stop ]; do nice python3 -B -u analysis/season-17-width/run.py $1 >> $S2_TMP/log-$1.txt 2>&1; r=$?; [ $r = 0 ] && break; [ $r = 3 ] || sleep 20; done
