"""1g: do the 13,158 pixels that LOCK's video lacks carry the quarter turn in the copy of 2022?   -> lost.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from lib import *
V,C=video("lock"),copy2022(); gone=~np.isfinite(V[...,0]); print("lost",gone.sum()); rng=np.random.default_rng(5); y,x=np.nonzero(gone); S=np.stack([surround(V[...,i]) for i in range(3)],-1)
def pick(cand):
    "for every lost pixel a random shown one among the moves given"
    out=np.full((len(y),3),np.nan); py,px=np.zeros(len(y),int),np.zeros(len(y),int); todo=np.ones(len(y),bool)
    for _ in range(60):
        d=np.array(cand)[rng.integers(0,len(cand),len(y))]; q,r=(y+d[:,0])%N,(x+d[:,1])%N; ok=todo&~gone[q,r]; out[ok]=V[q,r][ok]; py[ok],px[ok]=q[ok],r[ok]; todo&=~ok
    return out,py,px
F={"copy of 2022 as posted":C[gone]}
l,r=V[y,(x-1)%N],V[y,(x+1)%N]; F["average of left and right"]=np.nanmean(np.stack([l,r]),0); F["left one"]=l
F["one of the 8 nearest"]=pick([(i,j) for i in(-1,0,1) for j in(-1,0,1) if i or j])[0]
q,py,px=pick([(i,j) for i in range(-4,5) for j in range(-4,5) if i or j]); F["surroundings plus grain from within 4"]=np.clip(S[y,x]*(q+2)/(S[py,px]+2),0,255)
pairs=gone|np.rot90(gone)|np.rot90(gone,3); one=gone|np.rot90(gone)
for c,f in (("R-G",lambda a:a[...,0]-a[...,1]),("G-B",lambda a:a[...,1]-a[...,2])):
    print(c); 
    for n,v in F.items():
        a=V.copy(); a[gone]=v; z=less(f(a)); q=np.rot90(z); h=np.rot90(z,2); m1=gone|np.rot90(gone); m2=gone|np.rot90(gone,2)
        print("  %-40s"%n,"quarter",show(z,q,m1),"(%d pairs)"%(m1&np.isfinite(z*q)).sum(),"both lost",show(z,q,gone&np.rot90(gone)),"half",show(z,h,m2),"one pixel beside",*["%.3f"%cor(z,np.roll(q,d,(0,1)),gone|np.roll(np.rot90(gone),d,(0,1))) for d in((0,1),(1,0),(0,-1),(-1,0))])
