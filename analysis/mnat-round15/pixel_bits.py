"""Bits of the pixels read as letters, in every flat picture.   PY -B analysis/mnat-round15/pixel_bits.py > analysis/mnat-round15/pixel_bits.txt    (marks in CHECKS.txt, 5)"""
import numpy as np
Z=np.load("analysis/shared-sources/set.npz"); P={k:Z[k].astype(float) for k in Z.files}; L=P["LOYAL"]; P.update({"LOYAL top left":L[:128,:128],"LOYAL top right":L[:128,128:],"LOYAL bottom left":L[128:,:128],"LOYAL bottom right":L[128:,128:]})
letter=np.zeros(256,bool); letter[[32]+list(range(65,91))+list(range(97,123))]=1; good=letter.copy(); good[[ord(c) for c in ".,'-!?"]]=1; asc="the time of tomorrow is the bed of tracks there is always more "
def layers(a):
    g=a.mean(2); T=[(a[:,:,i]>(127 if .03<(a[:,:,i]>127).mean()<.97 else np.median(a[:,:,i]))).astype(np.uint8) for i in range(3)]; T.append((g>np.median(g)).astype(np.uint8)); T.append(np.stack(T[:3],2)); return T
def best(bits):
    "longest run of letters, spaces and . , ' - ! ? with at least 8 different signs: any start, 7 or 8 bits, both orders, both polarities"
    top=(0,"")
    for n in(7,8):
        w=2**np.arange(n)[::-1]; v=np.lib.stride_tricks.sliding_window_view(bits,n)
        for o in(w,w[::-1]):
            c0=(v@o).astype(np.uint8)
            for c in(c0,(2**n-1-c0).astype(np.uint8)):
                for s in range(n):
                    b=c[s::n]; bad=np.flatnonzero(~good[b]); e=np.r_[-1,bad,len(b)]; r=np.diff(e)-1
                    for i in np.argsort(-r)[:3]:
                        q=b[e[i]+1:e[i+1]]
                        if len(q)>top[0] and len(np.unique(q))>=8: top=(len(q),bytes(q.tolist()).decode())
    return top
def reads(a):
    r=(0,"")
    for T in layers(a):
        for M in((T,T[0::2],T[1::2],T[:,0::2],T[:,1::2])):
            for q in(M,M.swapaxes(0,1)): b=q.reshape(-1); r=max(r,best(b),best(b[::-1].copy()))
    return r
rng=np.random.default_rng(0); found=0; hits=[]
def disorder(a): n=a.shape[1]//5; q=a[rng.permutation(len(a))].copy(); s=np.concatenate([np.arange(k*5,k*5+5) for k in rng.permutation(n)]+[np.arange(n*5,a.shape[1])]); return q[:,s]
for k,a in P.items():
    r=reads(a); m=max(reads(disorder(a))[0] for _ in range(4 if a.size>3e5 else 10)); n=8 if len(k)%2 else 7; t=(asc*2)[:60]; bits=np.array([int(x) for ch in t for x in format(ord(ch),f"0{n}b")],np.uint8); b=a.copy(); i=rng.integers(3); f=b[:,:,i].reshape(-1); lo,hi=0.,255.
    if f.size>len(bits)+10: s=rng.integers(0,f.size-len(bits)); w=bits^(rng.random(len(bits))<.01); f[s:s+len(bits)]=np.where(w,hi,lo); b[:,:,i]=f.reshape(b.shape[:2]); p=reads(b); ok=p[0]>=12 and p[0]>m
    else: ok=None
    found+=bool(ok); hits.append(ok); print(f"{k:32s} longest {r[0]:3d} {r[1][:30]!r:34s} disordered at most {m:3d} | planted text {'too small' if ok is None else 'found' if ok else 'MISSED '+str(p[0])}{'   <-- LONGER' if r[0]>m and r[0]>=12 else ''}",flush=True)
print(f"planted texts found {found} of {sum(h is not None for h in hits)}")
