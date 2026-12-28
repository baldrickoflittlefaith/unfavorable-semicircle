"""Why do some slides score high?  Lists the best slides, how many rows and different colours their hits cover.   python3 -I analysis/dual-lock/check/golden_dual_slides.py"""
import numpy as np
N=769*769; g=np.fromfile("viewer/composites/one-offs/golden.rgb",np.uint8).reshape(-1,3)[:N].astype(int)
d=np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb",np.uint8).reshape(-1,3) for i in range(10)]).astype(int)
p=d[np.minimum(np.arange(N)*2+1,len(d)-1)]; rng=np.random.default_rng(21)
near=np.abs(g-np.roll(g,1,0)).max(1); near2=np.abs(g-np.roll(g,-1,0)).max(1); odd=np.flatnonzero((near>40)&(near2>40)&(np.ptp(g,1)>40)); G=g[odd]
def look(k,t=6):
    i=np.flatnonzero(np.abs(G-p[(odd-k)%N]).max(1)<=t); c=G[i]//16; return len(i),len(set(odd[i]//769)),len({tuple(x) for x in c.tolist()})
print("right place: hits, rows, different colours",look(0),"| within 2 levels:",look(0,2))
ks=rng.integers(2000,N-2000,3000); r=np.array([look(int(k)) for k in ks]); r2=np.array([look(int(k),2) for k in ks[:1500]])
print("3000 slides: average",r.mean(0).round(1),"highest each",r.max(0)); print("1500 slides within 2 levels: average",r2.mean(0).round(2),"highest each",r2.max(0))
for j in np.argsort(-r[:,0])[:5]: print("  slide",int(ks[j]),"hits, rows, colours",r[j].tolist())
print("small slides:",{k:look(k)[0] for k in (-3,-2,-1,1,2,3,769,-769)})
