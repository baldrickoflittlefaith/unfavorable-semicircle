#!/bin/sh
# run.sh PY WORK SILVERLIGHT LIBCEF QT5WEBKIT JFXWEBKIT HPS HP BRINE_BYTES LOCK.f32 DOOM3 TRAIN.txt PHOTOS.txt "HELD-OUT PROGRAMS" BROAD.webm BRILL.webm HULL.webm BELT_FOLDER : run in this folder. Written afterwards; not run from start to finish.
# WORK: empty folder outside the project. SILVERLIGHT: the 189 files (analysis/broad-program). HPS, HP: hps.tsv and hp.tsv of analysis/broad-rest. BRINE_BYTES: folder b of analysis/brine-rows. LOCK.f32: LOCK's sound, two sides, 48,000 a second.
# The programs are read as data and never run. TRAIN.txt, PHOTOS.txt: one path a line; the programs and photographs are named in sources.txt.
P="nice $1 -B"; W=$2; SL=$3; CEF=$4; QT=$5; JFX=$6; HPS=$7; HP=$8; BB=$9; shift 9; LOCK=$1; DOOM=$2; TR=$3; PH=$4; HO=$5; BROAD=$6; BRILL=$7; HULL=$8; BELT=$9; export OMP_NUM_THREADS=1
$P played.py $SL $CEF $QT $JFX $HPS $HP $W/played.pkl > played.txt; $P broad_icon.py "$BROAD" $SL $W > broad_icon.txt; $P figure.py $W broad-icons.png
for s in negative positive photos fit; do $P train.py $W $TR $s $PH > $W/$s.log; done; cp $W/fit.log training.txt
$P controls.py $W $W/rule.pkl k1 $HO > k1.txt; $P controls.py $W $W/rule.pkl k2 $LOCK > k2.txt; $P controls.py $W $W/rule.pkl k4 $DOOM > k4.txt; $P controls.py $W $W/rule.pkl k3 $HO > k3.txt
$P real.py $W $W/r-hull.pkl hull "$HULL"; $P real.py $W $W/r-brine.pkl brine $BB; $P real.py $W $W/r-belt.pkl belt "$BELT"; $P real.py $W $W/r-broad.pkl broad "$BROAD"; $P real.py $W $W/r-broadhigh.pkl broadhigh "$BROAD"; $P real.py $W $W/r-brill.pkl brill "$BRILL"
$P real.py $W $W/r-genuine.pkl genuine $W/played.pkl SL=$SL libcef=$CEF Qt5WebKit=$QT jfxwebkit=$JFX
$P passes.py $W $W/rule.pkl hull brine belt > pass-hull-brine-belt.txt; $P passes.py $W $W/rule.pkl broad > pass-broad.txt; $P passes.py $W $W/rule.pkl broadhigh > pass-broad-above-520.txt; $P passes.py $W $W/rule.pkl brill > pass-brill.txt; $P passes.py $W $W/rule.pkl genuine > pass-genuine.txt
$P quality.py "$BROAD" "$BRILL" $SL $JFX $HPS $BB $CEF $QT > quality.txt
