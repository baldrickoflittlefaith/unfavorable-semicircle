#!/bin/sh
# Waits until no other program has computed on the graphics card for five minutes; then exit status 0. Start a search only as: sh card_free.sh && ...
# The service that shares the card out (mps-server) does not count. A card that cannot be asked counts as busy.
n=0
while [ $n -lt 30 ]; do
  if q=$(nvidia-smi --query-compute-apps=process_name --format=csv,noheader) && ! echo "$q" | grep -v '^$' | grep -vq mps-server; then n=$((n+1)); else n=0; fi
  sleep 10
done
