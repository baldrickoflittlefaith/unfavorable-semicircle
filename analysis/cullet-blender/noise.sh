#!/bin/sh
# sh noise.sh SHAPEWORK WORK   from analysis/cullet-blender; SHAPEWORK holds cage.pkl and smooth.pkl
S=$1; W=$2; PY=${PY:-python3}; B=$W/env/v/bin/python; mkdir -p $W/work/noise results; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY -B -c "import pickle,numpy as np,sys; D=pickle.load(open('$S/smooth.pkl','rb')); M=pickle.load(open('$S/cage.pkl','rb')); np.savez('$W/work/prep.npz',P=D['P'],F=M['F'],n=D['normals'])"
$B -B displace.py $W/work/prep.npz $W/work/noise 7.9 1.82
cd ../..
for f in $W/work/noise/*.npy; do n=$(basename $f .npy); d=$W/work/noise/$n; mkdir -p $d; $PY -B -c "import pickle,numpy as np; M=pickle.load(open('$S/cage.pkl','rb')); M['X']=np.load('$f').astype(float).round().clip(0,255); pickle.dump(M,open('$d/cage.pkl','wb'))"
$PY -B analysis/cullet-shape/smooth.py $d > $d/smooth.txt; $PY -B analysis/cullet-shape/noise.py $d > $d/noise.txt; echo "$n done"; done
$PY -B analysis/cullet-blender/noise_score.py $W/work/noise analysis/cullet-shape > analysis/cullet-blender/results/noise.txt
