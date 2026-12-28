#!/bin/bash
# All of it, about an hour:  bash analysis/depth-order2/run.sh WORK ORDERFOLDER CLEANDIR PYTHON
# ORDERFOLDER: edges.npz, fold.npz, ev.npz from analysis/depth-order/run.sh. CLEANDIR: BRINE *.npy from depth-elsewhere/clean_brine.py. PYTHON: numpy, scipy, torch. Written afterwards; not run from start to end.
W=$1; O=$2; B=$3; V=$4; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ulimit -v 6000000; mkdir -p "$W"; P() { nice "$V" -B "$@"; }
P sides.py "../../one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4" "$O/edges.npz" "$O/fold.npz" "$W/sides.npz" > sides.txt
(cd "$W"; P "$OLDPWD/hum_inside.py") > hum_inside.txt; (cd "$W"; P "$OLDPWD/floor.py") > floor.txt      # both read sides.npz in the work folder
P one.py "$W/sides.npz" > one.txt; P net.py "$W/sides.npz" "$W/net.npz" > net.txt; P pitch.py "$W/sides.npz" "$W/pitch.npz" > pitch.txt
A=("$O/edges.npz" "$O/fold.npz" "$O/ev.npz" "$W/net.npz" "$W/pitch.npz"); P tune.py ../depth-order "${A[@]}" > tune.txt; P heldout.py ../depth-order "${A[@]}" "$W/S.npy" > heldout.txt; P wrong.py "$W/S.npy" > wrong.txt
P after64.py "$B" "$W/sides.npz" > after64.txt; P after64_check.py ../../brine/BRINE\ 3-*.webm "$W/sides.npz" "$W/S.npy" > after64_check.txt
P hum_places.py "$B" > hum_places.txt; P brine_short.py "$W/sides.npz" ../../brine/BRINE*.webm > brine_short.txt      # half an hour
P join5.py "$B" "$O/edges.npz" "$O/fold.npz" . > join5.txt      # also writes a .npy into CLEANDIR
