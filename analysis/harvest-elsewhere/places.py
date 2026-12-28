"""Every play of the three recordings in HARVEST, from 5 s pieces: python places.py > places.tsv   Row: recording, start (HARVEST second at which the recording's average begins), first and last piece found, pieces found of pieces possible, middle score."""
from lib import *; from lib import env,flat; import collections
x=np.memmap(W+"w/f37feab9.f32",np.float32,"r"); L=5*R; H=N-L; hits=collections.defaultdict(list); lk=0; T=[]
for nm in ("long","early","late"):
    a=recording(nm); y=irfft(flat(rfft(q:=resample(a,int(round(len(a)/8820*R)))),len(q)),len(q)); y=env(y,.05*y.std())
    for i in range(0,len(y)-L//2,L): s=np.pad(y[i:i+L],(0,max(0,L-len(y[i:i+L]))))-0; T.append((nm,i/R,rfft((s/np.linalg.norm(s)).astype(np.float32),N).conj(),rfft((s[::-1]/np.linalg.norm(s)).astype(np.float32),N).conj()))
for i in range(0,len(x),H):
    g=np.array(x[i:i+N]); y=clean(np.pad(g,(0,N-len(g))))
    if y is None: continue
    e=np.cumsum(np.r_[0.,y.astype(float)**2]); e=np.r_[e[L:]-e[:-L],np.full(L-1,1e12)]; e=1/np.sqrt(np.maximum(e,.02*L)).astype(np.float32); X=rfft(y)
    for nm,p,F,B in T:
        s=irfft(X*F,N)*e; lk=max(lk,float(np.abs(irfft(X*B,N)*e)[:H].max())); s=s[:H]
        while s.max()>.14:
            k=int(s.argmax()); hits[nm].append(((i+k)/R-p,p,float(s[k]))); s[max(0,k-R):k+R]=0
print("# highest backwards score %.3f; hits counted over 0.14"%lk)
for nm in hits:
    h=sorted(hits[nm]); G=[[h[0]]]
    for q in h[1:]: 
        if q[0]-G[-1][-1][0]<.004: G[-1].append(q)
        else: G.append([q])
    for g in sorted(G,key=lambda g:g[0][0]): p=[q[1] for q in g]; print("%s\t%.4f\t%.0f\t%.0f\t%d of %d\t%.2f"%(nm,np.median([q[0] for q in g]),min(p),max(p)+5,len(g),(max(p)-min(p))/5+1,np.median([q[2] for q in g])))
