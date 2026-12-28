#!/bin/bash
# bash run.sh PYTHON WORK TMP    PYTHON needs numpy and scipy. WORK: made by  bash analysis/work-folder.sh WORK videos sound . TMP: an empty folder (30 MB)
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; ulimit -v 6000000
nice "$1" -B step0.py "$2/x_all" "$3" > step0.txt
for i in 1 2 3; do nice "$1" -B step$i.py "$3" > step$i.txt; done
nice "$1" -B mp3.py "$3"; nice "$1" -B step4.py "$3" "$2/hunt/speech/files.tsv" > step4.txt
