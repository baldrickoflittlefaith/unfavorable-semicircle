"""python3 -B bybg.py REAL.npz SIM.npz ... : dots per video at each brightness, for videos of each background. Opaque dots of fixed odds give the same column everywhere except near the background. Added after colours.py"""
import sys,numpy as np; from dots import *
e=np.arange(8,249,16); B=[(16,30),(30,45),(55,62),(62,70),(70,78),(78,90),(90,140),(140,236)]
print('brightness '+' '.join('%4d'%x for x in e[:-1]+8))
for f in sys.argv[1:]:
    Y=load(f)[0]; v,q,d,b=find(Y); y=d+b[v]; n=np.bincount(v,minlength=len(b)); print(f.split('/')[-1])
    for lo,hi in B:
        k=(b>=lo)&(b<hi); w=k[v]; print('  %3d-%-4d '%(lo,hi)+' '.join('%4.2f'%x for x in np.histogram(y[w],e)[0]/max(k.sum(),1)),' videos',k.sum(),' dots %.2f'%n[k].mean(),' 200 or more %.2f'%((y[w]>=200).sum()/k.sum()))
