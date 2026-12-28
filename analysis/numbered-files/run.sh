# The whole test, written afterwards from the steps taken one by one; NOT run from start to finish. From the project folder: bash analysis/numbered-files/run.sh WORK PYTHON
# WORK: an empty folder (2 GB). LOOPS: the work folder of analysis/loops, with r/ and list.tsv. PYTHON needs numpy, scipy and numba. About 1.5 hours with two processes.
W=$1; PY="nice $2 -B"; D=analysis/numbered-files; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY $D/features.py $W/f 0 1; $PY $D/signs_again.py $W/f $W/g 0 1
$PY $D/joins.py $W/g 0 1 > $W/joins.tsv; $PY $D/followup.py $W/f $W/joins.tsv > $D/followup.txt; $PY $D/planted.py $W/f 0 1 > $D/planted.tsv
$PY $D/breaks.py > $D/breaks.tsv; $PY $D/breaks.py again
$PY $D/order.py $W/f 0 1 > $W/order.tsv; $PY $D/peaks.py $W/f > $D/peaks.txt      # HARVEST was run apart: order.py $W/f 0 1 harvest 3
$PY $D/pictures.py > $D/pictures.txt; $PY $D/pictures.py big; $PY $D/pictures_second.py CAB EL RIA "Season 9" > $D/pictures_second.txt      # MOTH was stopped after six of its lists
$PY $D/brother_steps.py > $D/brother_steps.txt
