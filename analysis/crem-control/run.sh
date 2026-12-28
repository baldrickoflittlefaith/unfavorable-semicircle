#!/bin/bash
# run.sh NEMO_PYTHON OUT : repeats this folder, from the project folder. About 5 hours on a shared 16 GB graphics card (it uses 5.2 GB). Written afterwards, not run from start to finish.
# NEMO_PYTHON: transformers 4.57.6, torch 2.12.0, nemo_toolkit 2.7.3, scipy 1.18.1, numba 0.68.1. Models: openai/whisper-large-v3, nvidia/parakeet-tdt-0.6b-v2. The recordings and texts are fetched slowly, one at a time.
set -e; H=analysis/crem-control; O=$2; P="nice $1 -B"; export HF_HUB_OFFLINE=1 OMP_NUM_THREADS=2 NUMBA_CACHE_DIR=$O/nbc PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True; mkdir -p $O/{audio,texts,verse,r}
grep -v '^#' $H/recordings.tsv | cut -f1-7 > $O/files.tsv
grep -v '^#' $H/recordings.tsv | while IFS=$'\t' read -r k g j f t s m u x; do [ -s "$O/audio/$f" ] || { curl -sSfL -A research-script/1.0 -o "$O/audio/$f" "$u"; sleep 4; }; echo "$m  $O/audio/$f" | md5sum -c --quiet; done
for g in 30830 43612 52533 30225 17936 30184 53333 19221 1322; do [ -s $O/texts/$g.txt ] || { curl -sSfL -A research-script/1.0 -o $O/texts/$g.txt https://www.gutenberg.org/cache/epub/$g/pg$g.txt; sleep 4; }; done; cp $O/texts/{19221,1322}.txt $O/verse/
$P $H/words.py $O/clean $O/audio/*.mp3; $P $H/prep.py $O
for s in clean crem strength memory main lines times small cremtest cremwords; do $P -W ignore $H/control.py $O $s; done      # a stopped main, lines, times or small goes on where it was
$P $H/report.py $O > $O/report.txt; $P $H/after.py $O > $O/after.txt; $P $H/people.py $O/verse > $O/people-count.txt
