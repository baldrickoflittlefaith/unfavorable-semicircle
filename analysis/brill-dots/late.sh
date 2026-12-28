# bash late.sh PYTHON TMP : simulated sets for the later part of the series, coded as its files are, with the same cap on the quality step
export PROFILE=main CAP=23 SECOND=; PY=$1; S=$2
$PY -B - <<X
import numpy as np; Z=dict(np.load('$S/lsample.npz')); np.savez('$S/lavg.npz',m=np.load('$S/late.npz')['m'][Z['pick']])
X
r(){ nice $PY -B simulate.py $S/lavg.npz $S/lsample.npz $1 $S/late-$2.npz $3 $4; }
r rgb rgb 10 21; r grey grey 10 22; r pure pure 10 23; r hsv hsv 10 24; r rgb:16:235 rgb16to235 10 25; r rgb:32:255 rgb32to255 10 26; r rgb:0:223 rgb0to223 10 27; r half rgbhalf 10 28; r rgb rgb-9to11 9-11 29; r rgb rgb-poisson poisson 30
