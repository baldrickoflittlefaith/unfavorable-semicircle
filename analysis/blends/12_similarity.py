#!/usr/bin/env python3
"""Masked similarity of the Twitter pictures and seasons 16/17 with each other and with the other pictures: lightness, missing cells ignored.
python3 -I 12_similarity.py GALLERY_WITH_SEASONS.npz EL.npz RIA.npz LEE.npz CAB_BW.npy MUL_META.npz OUT.tsv
Each picture becomes at most 48 cells a side; best |correlation| x sqrt(cells) over 8 orientations, 4 sizes, every shift with 40% of the smaller picture overlapping. The spread of all pairs is the yardstick."""
import sys,itertools,numpy as np
g=np.load(sys.argv[1]);L=lambda c:(c.max(-1)+c.min(-1))/2.;P={}
def raster(f,W,H):
    z=np.load(f);a=np.full((W*H,),np.nan);k=z["n"]<W*H;a[z["n"][k]]=L(z["rgb"][k]);return a.reshape(H,W)
P["EL"]=raster(sys.argv[2],70,70);P["RIA"]=raster(sys.argv[3],25,25);P["LEE"]=raster(sys.argv[4],128,128)
c=np.load(sys.argv[5]).reshape(32,32).astype(float);c[c==128]=np.nan;P["CAB"]=c
m=np.load(sys.argv[6]);a=np.full((4096,3),np.nan);a[m["mn"]]=m["mbg"];P["MUL"]=((253-a[:,0])+a[:,2]).reshape(64,64)/2
T=["EL","RIA","LEE","CAB","MUL","S16","S17"]
for k in g.files:
    if k not in("EL","LEE","CAB","MULN","MULbars"): P[k]=L(g[k][...,:3].astype(float))
def shrink(a,s):
    h,w=a.shape;f=s/max(h,w)
    H,W=max(4,round(h*f)),max(4,round(w*f));yi=(np.arange(h)*H//h);xi=(np.arange(w)*W//w);o=np.zeros((H,W));n=np.zeros((H,W));ok=~np.isnan(a);I=np.broadcast_to(yi[:,None],a.shape)[ok],np.broadcast_to(xi[None],a.shape)[ok]
    if H>=h and W>=w: return a
    np.add.at(o,I,a[ok]);np.add.at(n,I,1);need=.34*h*w/H/W;r=np.where(n>=max(1,need),o/np.maximum(n,1),np.nan);return r
N=128;rf,ir=np.fft.rfft2,lambda q:np.fft.irfft2(q,(N,N))
def pads(a):
    m=~np.isnan(a);v=np.where(m,a-np.nanmean(a),0)/max(1e-6,np.nanstd(a));p=np.zeros((N,N));q=p.copy();p[:a.shape[0],:a.shape[1]]=v;q[:a.shape[0],:a.shape[1]]=m;return rf(p),rf(p*p),rf(q),m.sum()
B={k:pads(shrink(v,48)) for k,v in P.items()};R=[]
for i,j in itertools.permutations(P,2):
    best=(-1,)
    for s in(48,40,32,25):
        t=shrink(P[i],s)
        for o in range(8):
            u=np.rot90(t,o//2)[:,::-1 if o%2 else 1];p,p2,q,n=pads(u);P1,P2,Q1,n1=B[j];C=lambda a,b:ir(a*np.conj(b))
            c=np.maximum(C(Q1,q),.5);sx,sy=C(P1,q),C(Q1,p);cv=C(P1,p)-sx*sy/c;vx=C(P2,q)-sx**2/c;vy=C(Q1,p2)-sy**2/c
            r=np.where((c>=.4*min(n,n1))&(c>60)&(vx>.05*c)&(vy>.05*c),cv/np.sqrt(np.maximum(vx*vy,1e-6)),0);z=np.arctanh(np.clip(np.abs(r),0,.999))*np.sqrt(c);k=int(z.argmax())
            if z.flat[k]>best[0]: best=(z.flat[k],r.flat[k],c.flat[k],s,o)
    R.append((best,i,j))
D={}
for b,i,j in R:
    k=tuple(sorted((i,j)));D[k]=max(D.get(k,(-1,)),b)
V=sorted(((v,k) for k,v in D.items()),reverse=True);z=np.array([v[0] for v,k in V]);print(len(V),"pairs; median %.1f, 95%% %.1f, 99%% %.1f"%(np.median(z),*np.percentile(z,[95,99])))
with open(sys.argv[7],"w") as f:
    f.write("score\trank_share\tr\tcells\tsize\torientation\tpair\n")
    for r,(v,k) in enumerate(V): f.write(f"{v[0]:.1f}\t{(r+1)/len(V):.3f}\t{v[1]:.2f}\t{v[2]:.0f}\t{v[3]}\t{v[4]}\t{k[0]}-{k[1]}\n")
