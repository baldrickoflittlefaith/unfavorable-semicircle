"Step 3g: do marks begin where the band's pixel is missing?   python -B analysis/fond-rows/missing.py PICS.npz WORKDIR"
import sys; from base import *
F,m,n,h,B=load(sys.argv[1]); own=~B&(m>40); H,W=m.shape; R=np.random.default_rng(6); lab=np.load(sys.argv[2]+"/marks.npz")["lab"]
uA=A&(own[30:].mean(0)<=.1); offb=(lab>0)&~A
miss=np.zeros((H,W),bool); miss[31:]=own[31:]&B[30:-1]&uA
ys,xs=np.where(miss[:227]); print("missing bands: %d in %d columns"%(len(ys),len(set(xs))))
for d,nm in ((-1,"row above"),(0,"same row"),(1,"next row")):
    r=[]; l=[]
    for y,x in zip(ys,xs):
        for s in (-1,1):
            if 0<=x+s<W and not A[x+s] and own[y+d,x+s]: r.append(offb[y+d,x+s]); l.append(offb[31:,x+s].sum()/max(own[31:,x+s].sum(),1))
    print("  %s: a lines' pixel beside it is off in %.3f of %d; anywhere in those columns %.3f"%(nm,np.mean(r),len(r),np.mean(l)))
near=lambda y,x:miss[y-1:y+1,max(x-2,0):x+3].any(); f=[]
for i in range(1,lab.max()+1):
    q=np.argwhere((lab==i)&~A)
    if (lab==i).sum()>=3 and len(q) and q[0,0]>=40: f.append(tuple(q[0]))
real=sum(near(*p) for p in f); T=[[near(y,x) for y in range(40,H)] for _,x in f]; D=np.array([sum(R.choice(z) for z in T) for _ in range(1000)])
print("marks with a lines' pixel: %d; with a missing band within 2 columns, same row or above: %d; slid %.1f, highest of 1000 %d"%(len(f),real,D.mean(),D.max()))
