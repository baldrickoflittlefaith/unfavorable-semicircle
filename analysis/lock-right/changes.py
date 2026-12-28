"""Reads out of the right channel which blocks differ from the block before: one mark for each good frame of the file, without knowing the file.
  python3 -I -B analysis/lock-right/changes.py LOCK.f32 OUT.npy > analysis/lock-right/changes.txt"""
import sys, numpy as np
R=48000; B=11815.4; P=B/160; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); I=np.arange(len(c))
# the slow filter (decay.py) is undone by comparing steps, y[n] - .9535 y[n-1], so that a change does not leak into later blocks
def blocks(o,B=B): e=np.arange(o,len(x),B/160); v=np.diff(np.interp(e,I,c))/P; v[1:]-=.9535*v[:-1]; n=len(v)//160; return v[:n*160].reshape(n,160)
def diff(b): d=np.abs(np.diff(b,axis=0)); return d
# the edge: a change should begin at the first old sample of a block. Try all 160 edges; the right one makes the fewest half-changed blocks
sc=[]
for k in range(160):
    d=diff(blocks(k*P)); a=d[:,:40].mean(1)>.03; z=d[:,120:].mean(1)>.03; sc.append((int((a|z).sum()),int((a^z).sum()),k))
s=sorted(sc); print("edge: changed blocks, blocks changed at one end only, start of the block in old samples. Best five:",s[:5]," middle:",s[80]," worst:",s[-1])
k=s[0][2]; b=blocks(k*P); d=diff(b).mean(1); m=d>.03; print("block edge at old sample",k,"=",round(k*P/R,4),"s;",len(b),"blocks; changed:",int(m.sum()),"; at marks .01/.02/.05/.1:",[int((d>t).sum()) for t in (.01,.02,.05,.1)])
r=np.diff(np.concatenate([[0],np.flatnonzero(m)+1,[len(b)]])); print("runs:",len(r)," longest:",sorted(r.tolist())[-12:]); print("runs of 1,2,3..16 blocks:",np.bincount(np.minimum(r,17),minlength=18)[1:].tolist())
print("changes per 200 blocks:",[int(m[i:i+200].sum()) for i in range(0,len(m),200)])
np.save(sys.argv[2],np.concatenate([[0],d]))
