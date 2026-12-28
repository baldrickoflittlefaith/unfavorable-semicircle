#!/bin/sh
# From the project folder: sh analysis/dual-solid/run.sh WORK OLD FACES PYTHON      Put together afterwards; the steps were run one by one.
# WORK: empty folder. OLD: folder with snap/ and work/ of analysis/dual-faces (old-unsub.npz and sheet-8-SMOOTH.npz are read). FACES: the WORK of analysis/dual-faces. PYTHON: numpy, scipy, numba, matplotlib.
W=$1; O=$2; F=$3; P="nice $4 -B"; D=analysis/dual-solid; L=$O/work; b() { n=$1; sh $D/old.sh $O remesh.py "$@" 2>&1 | grep RESULT; }
$P $D/end.py $F > $D/end.txt
$P $D/control.py $W A $L > $D/control-a.txt; $P $D/solid.py $W ctlA A 1.5 > $D/solid-a.txt     # withdrawn control
$P $D/control.py $W E $L > $D/control-e.txt; $P $D/solid.py $W ctlE E 1 1.5 2 3 > $D/solid-e.txt; CUBE=E $P $D/solid.py $W ctlE E 1.5 > $D/solid-e15.txt; $P $D/solid.py $W $F D 1.5 > $D/solid-d.txt
$P $D/inner.py $W $F D-1.5.npz > $D/inner.txt; for x in D E; do cp $W/$x-1.5-cube.npz $L/$x.npz; done; cp $L/D.npz $L/Dk.npz
s=smooth-8; T="$s+unsub=1 $s+unsub=2 $s+unsub=3"
b D smooth-6 smooth-7 smooth-7+unsub=1 smooth-7+unsub=2 smooth-7+unsub=3 smooth-7+unsub=4 smooth-7+tri=BEAUTY smooth-7+tri=SHORTEST_DIAGONAL $s $T $s+unsub=4 $s+collapse=197120 $s+planar=1 $s+planar=5 $s+tri=BEAUTY $s+tri=SHORTEST_DIAGONAL $s+smooth+collapse=197120 sharp-6 sharp-7 sharp-8 sharp-8+unsub=1 sharp-8+unsub=2 sharp-8+collapse=197120 blocks-6 blocks-7 blocks-8 blocks-9 sharp-9 smooth-9 smooth-9+collapse=197120 > $D/chains-d.txt
$P $D/score.py $W $L $F D > $D/score-d.txt; b E smooth-7 smooth-7+unsub=1 smooth-7+unsub=2 smooth-9 smooth-9+collapse=170492 $s $s+unsub=1 $s+unsub=2 $s+collapse=170492 $s+planar=1 > $D/chains-e.txt; CUBE=E $P $D/score.py $W $L ctlE E > $D/score-e.txt
$P $D/whole.py $L D > $D/whole-d.txt; $P $D/score.py $W $L $F D > $D/score-d2.txt; $P $D/look.py $W $L $F D $W/look-d.png > $D/look.txt; CUBE=E $P $D/look.py $W $L ctlE E $W/look-e.png >> $D/look.txt
b Dk $s $T $s+collapse=197120 > $D/chains-dk.txt; $P $D/score.py $W $L $F Dk > $D/score-dk.txt
CUBE=E $P $D/match.py $W $L ctlE E@$s+unsub=2 E@$s+unsub=1 E@$s E@$s+collapse=170492 > $D/match-e.txt; $P $D/match.py $W $L $F Dk@$s+unsub=2 Dk@$s+unsub=1 Dk@$s+unsub=3 Dk@$s Dk@$s+collapse=197120 > $D/match-d.txt
CUBE=E $P $D/corners.py $W $L ctlE E@$s+unsub=2 E@$s+unsub=1 E@$s+collapse=170492 E@$s > $D/corners-e.txt; $P $D/corners.py $W $L $F Dk@$s+unsub=2 Dk@$s+unsub=1 Dk@$s+unsub=3 Dk@$s+collapse=197120 Dk@$s > $D/corners-d.txt
(cd $D && $4 -B -c "import sys; W,L=sys.argv[1:3]; sys.argv=['x',W]
from work import *; from score import load
V,T,_=load(L+'/Dk@smooth-8+unsub=2.npz'); np.savez(W+'/B-list.npz',V=level(V.astype(float)),T=T)" $W $L); $P $D/control.py $W B $W/B-list.npz > $D/control-b.txt; $P $D/solid.py $W ctlB B 1.5 > $D/solid-b.txt; cp $W/B-1.5-cube.npz $L/Bk.npz
b Bk $T $s+collapse=190946 > $D/chains-bk.txt; $P $D/score.py $W $L ctlB Bk > $D/score-bk.txt
for g in 1 0.5 0; do echo "GRAIN $g"; GRAIN=$g $P $D/corners.py $W $L $F Dk@$s+unsub=2 Dk@$s+unsub=1 Dk@$s+unsub=3; done > $D/grain.txt; $P $D/fendside.py $F $L > $D/fendside.txt
$P $D/match.py $W $L $F Dk@$s+unsub=2!first Dk@$s+unsub=2!last > $D/match-turned.txt; CUBE=E $P $D/match.py $W $L ctlE E@$s+unsub=2!first E@$s+unsub=2!last >> $D/match-turned.txt
$P $D/turn.py $W $L $F Dk > $D/turn.txt; CUBE=E $P $D/turn.py $W $L ctlE E >> $D/turn.txt; for x in "$F Dk" "ctlB Bk"; do $P $D/lost.py $W $L $x; done > $D/lost.txt; $P $D/figure.py $W $L $F
