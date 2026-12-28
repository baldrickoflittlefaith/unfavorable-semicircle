#!/bin/sh
# run.sh WORK PY PACKAGES... : the steps in order, from the project folder. Written afterwards; not run from start to finish. About one hour with a graphics card.
# WORK: empty folder. PY: python with numpy, scipy, torch. PACKAGES: FOLDER=LABEL for every unpacked package of files.txt (opened with 7z only). B: broad.npy of analysis/hull-broad-bytes; F: BRILL 49999 as raw 32-bit floats, 48,000 a second; H: p.i16 and clean.npy of analysis/harvest-bytes; L: LOCK as in analysis/lock-right/screen.py; V: folder made by analysis/slim-right/read.py; MS: folder with Microsoft's installers
W=$1; PY="nice $2 -B"; shift 2; D=analysis/program-files; N=analysis/season15/inputs/noise.pkl
gcc -O2 -shared -fPIC -o $W/vox.so $D/vox.c
$PY $D/corpus.py $W/c "$@"; $PY $D/dedup.py $W/c $W/d
$PY $D/pieces.py $W/p.npz $B $F $V $H/p.i16 $H/clean.npy $N BELT20.mp4 BRINE5.mp4 BRINE4.mp4 LOCUS9.webm
$PY $D/seek.py $W/d $W/p.npz $W/vox.so $W/r_all.tsv; $PY $D/leads.py $W/r_all.tsv > $D/leads.txt
# controls: a corpus "ctl" of the two libcef.dll, Shotcut's Qt5WebKit.dll and the fire effect, made with corpus.py
$PY $D/seek.py $W/ctl $W/p.npz $W/vox.so $W/r_ctl.tsv; $PY $D/reach.py make $W/ctl $W/vox.so $F $W/reach.npz; $PY $D/seek.py $W/ctl $W/reach.npz $W/vox.so $W/r_reach.tsv; $PY $D/reach.py read $W/r_reach.tsv > $D/reach.txt
$PY $D/gsm.py $W/c $L $N x --known > $D/gsm_known.txt; $PY $D/gsm.py $W/c $L $N $W/r_gsm.tsv
$PY $D/sizes.py $W/c > $D/sizes.txt; $PY $D/end.py $B > $D/end.txt; $PY $D/after.py $B > $D/after.txt; $PY $D/signed.py $B $W/c > $D/signed.txt; $PY $D/msft.py $B > $D/msft.txt
$PY $D/endcheck.py $B $MS $W > $D/endcheck.txt; $PY $D/cert.py $B $MS/vc2012x64.exe $W/v12.der > $D/cert.txt
$PY $D/second.py viewer/mp4/series/broad-3.mp4 $MS/vc2012x64.exe $MS/vc2013x64.exe D3DCOMPILER_47 > $D/second.txt
