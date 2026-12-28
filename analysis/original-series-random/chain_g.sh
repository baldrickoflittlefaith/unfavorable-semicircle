#!/bin/sh
# Run G, second stage: build/chain_deep (mark 25) on every line of hits_g.txt, in NPARTS parts side by side; usage: chain_g.sh PART NPARTS
awk -v p=$1 -v n=$2 'NR%n==p' hits_g.txt | while read o s k w; do
  echo "$s $k $w" | nice -n 10 build/chain_deep real_best.txt "$o" | sed "s/^/$o /"; done
