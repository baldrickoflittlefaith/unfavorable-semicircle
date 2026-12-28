#!/bin/bash
# All of it:  bash analysis/depth-elsewhere/run.sh WORKFOLDER ORDERFOLDER DEPTHFOLDER PYTHON      (about an hour and a half, nearly all of it the search)
# ORDERFOLDER holds edges.npz and fold.npz from analysis/depth-order/run.sh, DEPTHFOLDER holds long_snd.npz from analysis/depth/run.sh. PYTHON needs numpy, scipy and torch with a graphics card.
W=$1; O=$2; K=$3; V=$4; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True; mkdir -p "$W/brine" clips
G="systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 nice $V -B"; C="nice $V -B"
nice python3 -I inventory.py > inventory.txt
$G search.py list.tsv "$W/all" > "$W/all.log"                       # left, right, and right minus what the left predicts
python3 -I summarise.py "$W/all.tsv" > search.txt; cp "$W/all.tsv" search.tsv
$G known.py > known.txt; $G known21.py "$K/long_snd.npz" > known21.txt
(cd ../..; $C analysis/depth-elsewhere/clean_brine.py "$W/brine" brine/BRINE*.webm)
$G brine_find.py "$W/brine" > brine_find.txt
$C grid.py "$W/brine" "$O/edges.npz" "$O/fold.npz" > grid.txt
{ echo "250 to 1,700 Hz"; $C odd_one.py "$W/brine" "$O/edges.npz" "$O/fold.npz"; echo "40 to 1,700 Hz"; $C odd_one.py "$W/brine" "$O/edges.npz" "$O/fold.npz" 40; } > odd_one.txt
$C join.py "$W/brine" "$O/edges.npz" "$O/fold.npz" clips > join.txt; $G soften.py "$W/brine" clips
$C tone.py "$W/brine" "$O/edges.npz" "$O/fold.npz" > tone.txt
{ for q in "160096-N5h97Gf8Zo4.webm 1 106" "953125-tr_dh3DRP44.webm 1 88.8"; do set -- $q; $C near.py "archive-org/unfavorablesemicircle_201912/youtube2/$1" $2 $3; done; } > near.txt
