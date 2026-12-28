"""Takes the silences out of RELOCK's sound.  python -B restore.py WORK RELOCK.webm     Writes WORK/restored.f32 (two sides, 44,100 a second) and WORK/kept.npy (numbers of the periods kept)"""
import sys
from across import *
W,f=sys.argv[1:3]; R=load(f); K=int(len(R)/P)-1; a=np.round(E0+np.arange(K)*P+15).astype(int); lev=np.stack([np.sqrt((R[i:i+570].astype(float)**2).mean(0)) for i in a]).max(1); np.save(W+"/level.npy",lev)
dead=lev<.026
# a period is empty when its middle, away from the smear at both ends, is empty: limit 0.002 inside quiet stretches
mid=np.stack([np.sqrt((R[i+150:i+420].astype(float)**2).mean(0)) for i in a]).max(1); np.save(W+"/mid.npy",mid)
keep=~dead; keep[52490:53010]=mid[52490:53010]>.002
k=np.flatnonzero(keep); print("periods",K,"kept",len(k),"taken out",K-len(k),"length %.2f s"%(len(k)*(P-G)/SR))
out=[]
for i in k:
    s=int(np.ceil(E0+i*P)); e=int(np.floor(S0+(i+1)*P)); out.append(R[s:e+1])
j=np.cumsum([len(o) for o in out])[:-1]; y=np.concatenate(out).copy()
for q in j:                                    # two values on each side of a join carry the smear of the compression: a straight line in their place
    for c in (0,1): y[q-2:q+2,c]=np.interp(np.arange(q-2,q+2),[q-3,q+2],[y[q-3,c],y[q+2,c]])
y.astype("<f4").tofile(W+"/restored.f32"); np.save(W+"/kept.npy",k); print("restored values",len(y),"= %.2f s"%(len(y)/SR))
