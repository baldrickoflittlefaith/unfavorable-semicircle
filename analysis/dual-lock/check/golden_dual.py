"""Separate check: does GOLDEN hold DUAL's colours at the same pixel numbers?   python3 -I analysis/dual-lock/check/golden_dual.py DUAL_FILE...
Uses only the two videos.  A pixel counts if all three colours are within 6.  Dull or common colours are left out, so flat areas can't make chance matches.
Compare with DUAL slid by 2,000 random amounts, and with neighbours in GOLDEN: a borrowed pixel should stand out from its surroundings."""
import numpy as np, sys
N=769*769; g=np.fromfile("viewer/composites/one-offs/golden.rgb",np.uint8).reshape(-1,3)[:N].astype(int)
d=np.concatenate([np.fromfile(f,np.uint8).reshape(-1,3) for f in sys.argv[1:]]).astype(int); print("DUAL frames",len(d),"GOLDEN frames",len(g))
rng=np.random.default_rng(21)
for step in ([len(d)/N] if abs(len(d)/N-round(len(d)/N))<.01 else [len(d)/N,1,2]):
    p=d[np.minimum((np.arange(N)*step+step/2).astype(int),len(d)-1)]
    near=np.abs(g-np.roll(g,1,0)).max(1); near2=np.abs(g-np.roll(g,-1,0)).max(1); odd=(near>40)&(near2>40)&(np.ptp(g,1)>40)   # colourful, and unlike both neighbours
    hit=lambda q:(odd&(np.abs(g-q).max(1)<=6))
    h=hit(p); s=np.array([hit(np.roll(p,int(k),0)).sum() for k in rng.integers(2000,N-2000,2000)])
    i=np.flatnonzero(h); print(f"frames per point {step:.3f} | stand-out pixels in GOLDEN {odd.sum()} | same as DUAL's point with the same number: {h.sum()}, in {len(set(i//769))} rows | DUAL slid: average {s.mean():.1f}, highest {s.max()} of 2000")
    if len(i): print("   e.g.",[(int(k),tuple(int(v) for v in g[k]),tuple(int(v) for v in p[k])) for k in i[::max(1,len(i)//5)][:5]]); print("   by quarter (top left, top right, bottom left, bottom right):",[int(((i//769<384)==a)[(i%769<384)==b].sum()) for a in (True,False) for b in (True,False)])
