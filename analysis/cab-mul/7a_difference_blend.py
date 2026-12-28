#!/usr/bin/env python3
"""Test that MUL colours are |orange - N|. python3 -I 7a_difference_blend.py DATA_FOLDER"""
import numpy as np,sys
S=sys.argv[1];b=np.load(S+"/meta.npz")["mbg"]; R=253-b[:,0];G=b[:,1];B=b[:,2]
noise=(R>12)&(R<240)&(B>12)&(B<240); print("n",noise.sum(),"corr R',B",np.corrcoef(R[noise],B[noise])[0,1])
m=noise&(np.abs(R-B)<15);v=(R+B)[m]/2;g=G[m]
for lo in range(0,256,16):
    k=(v>=lo)&(v<lo+16)
    if k.sum(): print(lo,k.sum(),"median G",np.median(g[k]),"|155-v|",abs(155-lo-8),"median abs err",round(float(np.median(np.abs(g[k]-np.abs(155-v[k])))),1), "alt linear",155-55*(lo+8)/255)
v=(R+B)[noise]/2;g=G[noise];rng=np.random.default_rng(0)
e=np.abs(g-np.abs(155-v)).mean();s=[np.abs(rng.permutation(g)-np.abs(155-v)).mean() for _ in range(2000)];print("mean err all",e,"shuffled",np.mean(s),min(s))
