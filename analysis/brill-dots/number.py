"""python3 -B number.py REAL.npz SAMPLE.npz SIM.npz ... : how many dots a video has, real (all, and the videos the simulation copied) against SIMULATED"""
import sys,numpy as np; from dots import *
bins=[0,30,45,55,65,90,140,256]
def show(name,Y):
    v,q,d,b=find(Y); n=np.bincount(v,minlength=len(Y)); h=np.bincount(np.minimum(n,13),minlength=14)/len(n)*100
    print(f"{name:22s} videos {len(n)} mean {n.mean():.3f} variance {n.var():.3f}  11 or more {np.mean(n>10)*100:.2f}%  0 to 12, 13+ in %:",' '.join('%.1f'%x for x in h))
    print(' '*22,'by background',' | '.join('%d-%d: %d, %.2f, %.2f'%(lo,hi,k.sum(),n[k].mean(),n[k].var()) for lo,hi in zip(bins,bins[1:]) if (k:=(b>=lo)&(b<hi)).sum()>9),' | lighter %.1f%%'%(100*np.mean(d>0)))
Y,_,_=load(sys.argv[1]); show('REAL all',Y); show('REAL, copied ones',Y[np.load(sys.argv[2])['pick']])
for f in sys.argv[3:]: show('SIMULATED '+f.split('/')[-1][4:-4],load(f)[0])
