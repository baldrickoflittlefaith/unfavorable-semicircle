"""python3 -B analysis/lock-right/figure.py LOCK.f32 DOOM3.exe      (from the project's top folder) writes held-frames.png"""
import sys, numpy as np; sys.path[:0]=["analysis/diagrams-sound","analysis/lock-right"]
from look import *; from gsm import right, decode, slow, P
v=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(v)]); e=np.arange(15*P,len(v),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P
A=v[:len(v)//160*160].reshape(-1,160)[4240:4940]; b=open(sys.argv[2],"rb").read(); B=slow(decode(b[2000011:2000011+33*700])[::-1]).reshape(-1,160)
f,ax=plt.subplots(1,2,figsize=(20,13.5)); f.subplots_adjust(.07,.09,.985,.94,.12)
for a,d,t in zip(ax,(A,B),("LOCK, right channel","Part of DOOM3.exe, read as GSM phone sound")):
    a.imshow(d,cmap="gray",vmin=-1,vmax=1,aspect="auto",interpolation="nearest",extent=(0,160,700,0)); a.set_title(t,fontsize=28,pad=16); a.set_xticks([0,40,80,120,160]); a.set_yticks([0,200,400,600]); a.set_xlabel("sample in the block",color=INK)
ax[0].set_ylabel("block, one below the other",color=INK); f.savefig("analysis/lock-right/held-frames.png",dpi=70)
