#!/usr/bin/env python3
"""Do MUL's two barred figures (deep blue D, green G) have the same shape? python3 -I 5_mul_shape_match.py CAB_MUL_DATA_DIR
Best overlap over shifts (8 orientations) against G with its cells rearranged: (a) anywhere in its box, (b) columns shuffled, bars kept (vertical runs), (c) rows kept, slid sideways."""
import sys,itertools,numpy as np
b=np.load(sys.argv[1]+"/meta.npz");c=np.full((4096,3),999.);c[b["mn"]]=b["mbg"];c=c.reshape(64,64,3);rng=np.random.default_rng(0)
def mask(p,r0,r1,c0,c1): return (np.abs(c[r0:r1,c0:c1]-p).max(2)<=8)
D=mask((0,10,255),37,46,26,39);G=mask((0,88,0),50,58,28,40)
trim=lambda m:m[np.ix_(np.flatnonzero(m.any(1))[0]+np.arange(np.ptp(np.flatnonzero(m.any(1)))+1),np.flatnonzero(m.any(0))[0]+np.arange(np.ptp(np.flatnonzero(m.any(0)))+1))]
D,G=trim(D),trim(G);show=lambda m:"\n".join("".join("#" if v else "." for v in r) for r in m);print("D\n"+show(D)+"\nG\n"+show(G))
def best(a,t):
    H,W=a.shape;h,w=t.shape;p=np.zeros((H+2*h,W+2*w));p[h:h+H,w:w+W]=a;r=(-1,)
    for y in range(H+h+1):
        for x in range(W+w+1):
            q=p[y:y+h,x:x+w];o=(q*t).sum();u=a.sum()+t.sum()-o;r=max(r,(o/u,int(o),y-h,x-w))
    return r
ors=lambda t:[np.rot90(t,k)[:, ::s] for k in range(4) for s in(1,-1)]
real=best(D,G);allr=[best(D,o)[0] for o in ors(G)];print("same way up: Jaccard, shared cells, shift",real,"\nall 8 orientations",np.round(allr,2))
def nulls(kind):
    if kind=="anywhere": q=rng.permutation(G.ravel()).reshape(G.shape)
    elif kind=="columns shuffled": q=G[:,rng.permutation(G.shape[1])]
    else: q=np.stack([np.roll(r,rng.integers(G.shape[1])) for r in G])
    return best(D,q)[0]
for k in("anywhere","columns shuffled","rows slid"):
    s=np.array([nulls(k) for _ in range(1500)]);print(k,"mean %.3f max %.3f p=%.4f"%(s.mean(),s.max(),((s>=real[0]).sum()+1)/1501))
