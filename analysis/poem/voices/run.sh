#!/bin/bash
# run.sh NEMO_PYTHON VERSEDIR OUT : repeats this folder, from the project folder. About 2 hours on a 16 GB graphics card (it uses about 6 GB). Nothing leaves the machine.
# NEMO_PYTHON: transformers 4.57.6, torch 2.12.0, numba (as for ../crem/run.sh). VERSEDIR: Gutenberg 19221.txt and 1322.txt, fetched as in ../crem/run.sh.
set -e; export HF_HUB_OFFLINE=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True NUMBA_CACHE_DIR=$3/nbc; H=analysis/poem/voices; mkdir -p $3
nvidia-smi --query-gpu=memory.used --format=csv      # look first: is the card free?
for j in crem crem2 rapid broad zufcho redloc crem3; do nice $1 -I $H/voices.py $2 $j > $3/$j.txt; done
nice $1 -I $H/listen.py > $3/listen.txt
