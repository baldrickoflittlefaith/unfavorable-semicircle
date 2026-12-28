#!/bin/bash
# run.sh NEMO_PYTHON WORKDIR OUT : repeats this folder, from the project folder. WORKDIR = the OUT of ../crem-control/run.sh (recordings, verse, r/strength.json; only read). Written afterwards, not run from start to finish.
# About 80 minutes on a shared 16 GB graphics card (it uses 4.7 GB); one program at a time, under 6 GB of memory. CPU=1 uses the processor instead. 'times' was run that way, in 11 minutes.
set -e; H=analysis/crem-end; P="nice -n 15 $1 -B -W ignore"; export HF_HUB_OFFLINE=1 OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=$3/nbc PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True; mkdir -p $3
$P $H/voice.py > $H/voice.txt
$P $H/end.py $2 $3 letters > $H/letters.txt
for s in check times control crem tail; do $P $H/end.py $2 $3 $s > $3/$s.log; done      # a stopped 'control' goes on where it was
$P $H/report.py $3 > $H/report.txt; $1 -B $H/figure.py $3
