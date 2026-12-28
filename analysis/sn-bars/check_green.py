"""Separate check: is number 8 really higher than 3 and 19 in RATE's mid-tones, or do the bars only make it look so?
The bars hide number 19 more often than number 8.  So: draw what the bars would show if the true colour were plain grey (8 = 19 = 3) and compare.
python3 -I analysis/sn-bars/check_green.py"""
import numpy as np
rng=np.random.default_rng(11); W={k:[i for i in range(-(-k//2)+1,k+1) if i<=38] for k in range(2,51)}
def limits(a):
    u=np.zeros((39,a.shape[1]),int)
    for k,x in W.items():
        for i in x: u[i]=np.maximum(u[i],a[k-1])
    return u
def bars(u):
    a=np.full((50,u.shape[1]),38)
    for k,x in W.items(): a[k-1]=u[x].min(0)
    return a
for n in ("rate","belt"):
    a=np.fromfile(f"viewer/composites/columns/{n}.col",np.uint8).reshape(50,-1).astype(int); L=limits(a); r=L[3]
    for lo,hi in ((3,5),(6,15),(16,25)):
        m=(r>=lo)&(r<=hi); R=r[m]; N=len(R)
        if N<50: continue
        def sim(g,b):
            u=rng.integers(1,39,(39,N)); u[3]=R; u[8]=np.clip(g,0,38); u[19]=np.clip(b,0,38); l=limits(bars(u)); return (l[8]>R+4).mean(),(l[19]>R+4).mean(),(l[8]).mean(),l[19].mean()
        obs=((L[8][m]>R+4).mean(),(L[19][m]>R+4).mean(),L[8][m].mean(),L[19][m].mean())
        f=lambda t:" ".join(f"{v:.2f}" for v in t)
        print(f"{n}, number 3 from {lo} to {hi}: {N} pixels | surely above number 3 by 5+: 8th {obs[0]:.2f}, 19th {obs[1]:.2f} (lowest possible averages {obs[2]:.1f}, {obs[3]:.1f}) | if plain grey: {f(sim(R,R))} | if both were 12 higher: {f(sim(R+12,R+12))}")
