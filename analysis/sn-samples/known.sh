#!/bin/bash
# known.sh PYTHON-WRAPPER : the known positives through claim.py
P=$(cd "$(dirname "$0")/../.." && pwd); C=$(ls $P/archive-org/unfavorablesemicircle_201912/youtube2/♐CLEAN\ 0-*.webm); R=$(ls $P/one-offs/second-channel/REDLOC-*.webm | head -1); D=$(ls $P/one-offs/first-channel/♐DELOCK-*.mp4 | head -1)
cd "$(dirname "$0")"
$1 claim.py "$C" 0 12 0.4 1000 "$C" 0 .98 9.05 0 100
$1 claim.py "$C" 0 50 0.8 500 "$C" 0 .98 9.05 0 1060
$1 claim.py "$D" 0 85 1 1000 "$R" 0 .98 9.05 100 200
$1 claim.py "$D" 0 90 1 1000 "$R" 0 .98 9.05 100 200
