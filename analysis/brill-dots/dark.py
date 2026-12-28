"""python3 -B dark.py REAL.npz SIM.npz ... : brightness of every dot found in the darkest videos (background under 30), where nearly none can hide. Added after colours.py"""
import sys,numpy as np; from dots import *
e=np.arange(16,241,16)
for f in sys.argv[1:]:
    Y,U,V=load(f); b=np.median(Y.reshape(len(Y),-1),1); k=b<30; Y,U,V=Y[k],U[k],V[k]; v,q,d,b=find(Y); y=d+b[v]; r,c=q//50,q%50
    inn=(r%8>0)&(r%8<7)&(c%8>0)&(c%8<7)
    print(f"{f.split('/')[-1]:22s} videos {k.sum()} dots/video {len(y)/k.sum():.2f} mean {y.mean():.1f} sd {y.std():.1f} 1/5/25/50/75/95/99% {' '.join('%.0f'%x for x in np.percentile(y,[1,5,25,50,75,95,99]))} | per 16 levels, %: {' '.join('%.1f'%x for x in np.histogram(y,e)[0]/len(y)*100)}")
