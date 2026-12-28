"""Descriptions added after looking (see CHECKS.txt).   python3 -I analysis/speckle/closer.py PICS.npz"""
import numpy as np, sys
Z=np.load(sys.argv[1]); N=769*769
G=Z["GOLDEN-2022"].astype(int); g=G.reshape(-1,3); D=Z["DUAL"].reshape(-1,3).astype(int); V=Z["GOLDEN"].reshape(-1,3).astype(int)
panel={"top left":np.s_[:384,:384],"top right":np.s_[:384,384:],"bottom left":np.s_[384:,:384],"bottom right":np.s_[384:,384:]}
print("GOLDEN 2022: exact colours")
for k,s in panel.items():
    u,c=np.unique(G[s].reshape(-1,3),axis=0,return_counts=True); o=np.argsort(-c); cc=c[o]/c.sum(); print(f"  {k}: {len(u)} different colours, top 16 hold {cc[:16].sum():.3f}, top 64 {cc[:64].sum():.3f} | commonest",[(tuple(u[i].tolist()),round(100*c[i]/c.sum(),1)) for i in o[:9]])
for name in ("LOCK",): u,c=np.unique(Z[name].reshape(-1,3),axis=0,return_counts=True); print(name,"2022:",len(u),"different colours in",c.sum(),"pixels; commonest hold",np.sort(c)[::-1][:5].tolist())
u,inv,c=np.unique(g,axis=0,return_inverse=True,return_counts=True); rare=c[inv.ravel()]<=5; hit=lambda q,t:(np.abs(g-q).max(1)<=t); rng=np.random.default_rng(23)
print("GOLDEN 2022 pixels whose exact colour is used 5 times or fewer:",int(rare.sum()))
for t in (0,2,6):
    s=[int((hit(np.roll(D,int(k),0),t)&rare).sum()) for k in rng.integers(2000,N-2000,200)]; print(f"   within {t} of DUAL's point with the same number: {int((hit(D,t)&rare).sum())} | 200 slides: mean {np.mean(s):.1f}, highest {max(s)} | one to five places either way:",{k:int((hit(np.roll(D,k,0),t)&rare).sum()) for k in (-5,-3,-2,-1,1,2,3,5)})
h=np.flatnonzero(hit(D,6)&rare); print("   those: rows",len(set(h//769)),"columns",len(set(h%769)),"gaps between them: mean",round(np.diff(h).mean()),"spread",round(np.diff(h).std()),"(even scatter gives spread = mean) | by panel",[int(((h//769<384)==a)[(h%769<384)==b].sum()) for a in (1,0) for b in (1,0)]); np.save(sys.argv[1].replace("pics.npz","dualhits.npy"),h)
print("LOCK 2022: how the grain grows with brightness (7 x 7 surroundings, the pixel itself left out)")
L=Z["LOCK"].astype(float)
for ch,nm in enumerate(("red","green","blue")):
    a=L[...,ch]; m=(sum(np.roll(a,(i,j),(0,1)) for i in range(-3,4) for j in range(-3,4))-a)/48; print(" ",nm,"surroundings: average, spread, share under 4, highest |"," | ".join(f"{lo}-{hi}: {a[q].mean():.0f}, {a[q].std():.0f}, {(a[q]<4).mean():.2f}, {a[q].max():.0f}" for lo,hi in ((0,2),(2,5),(5,10),(10,20),(20,40),(40,60),(60,90),(90,140)) if (q:=(m>=lo)&(m<hi)).sum()>100))
print("LOCK 2022, after looking: bell-shaped noise cut off at black? From the average and the share under 4, work out its strength and predict the spread")
from math import erf,exp,pi
Phi=lambda x:.5*(1+erf(x/2**.5)); phi=lambda x:exp(-x*x/2)/(2*pi)**.5; a=L.reshape(-1,3).reshape(250,250,3)
for lo,hi in ((2,5),(5,10),(10,20),(20,40),(40,60),(60,90),(90,140)):
    v=[]
    for ch in range(3): c=a[...,ch]; m=(sum(np.roll(c,(i,j),(0,1)) for i in range(-3,4) for j in range(-3,4))-c)/48; v.append(c[(m>=lo)&(m<hi)])
    v=np.concatenate(v); z=(v<4).mean(); best=min((abs(max(0,b*Phi(b/s)+s*phi(b/s))-v.mean()),s,b) for s in np.arange(10,120,.5) for b in [4-s*next(x for x in np.arange(-4,4,.01) if Phi(x)>=z)])
    s,b=best[1:]; e2=(b*b+s*s)*Phi(b/s)+b*s*phi(b/s); print(f"   surroundings {lo}-{hi}: average {v.mean():.0f}, share under 4 {z:.2f} -> strength {s:.0f}; spread predicted {(e2-v.mean()**2)**.5:.0f}, measured {v.std():.0f}")
H=Z["HARVEST"]; print("HARVEST: share of non-black pixels that are pure (each colour within 25 of 0 or 255), by panel")
for k,q in (("top left",np.s_[2:320,:400]),("top right",np.s_[2:285,405:]),("bottom",np.s_[326:628,:])):
    f=H[q].reshape(-1,3); f=f[f.max(1)>=25]; print("  ",k,len(f),round(float(((f<=25)|(f>=230)).all(1).mean()),2))
