"""3, the wider fit for candidates: likeness between the disc's edge (24) and 60 pixels, in the two halves of the common area; the lower half counts.  Rivals: the picture's 20 next-best transformations, each fitted the same way.
Use: python3 -B copies_wide.py NAMES... > copies_wide.txt"""
import sys; sys.path.insert(0,"analysis/mnat-round3"); import numpy as np; from scipy.ndimage import map_coordinates; from copies import prep,run,refine
def wide(P,M,c,q,t,m,s,R=60):
    yy,xx=np.mgrid[-R:R+1,-R:R+1]; x=xx*(-1 if m else 1); a=np.deg2rad(t); u=(np.cos(a)*x+np.sin(a)*yy)/s; v=(-np.sin(a)*x+np.cos(a)*yy)/s; f=lambda Q,y,z,o: map_coordinates(Q.astype(float),[y,z],order=o,mode="constant")
    A=f(P,c[0]+v,c[1]+u,1); B=f(P,q[0]+yy,q[1]+xx,1); ok=(f(M,c[0]+v,c[1]+u,0)>.5)&(f(M,q[0]+yy,q[1]+xx,0)>.5)&(np.hypot(yy,xx)>25)&(np.hypot(yy,xx)<=R)&(np.hypot(c[0]+v-q[0]-yy,c[1]+u-q[1]-xx)>12)   # parts laid on themselves do not count
    if ok.sum()<1200: return None
    H=[]
    for z in (yy,xx):
        k=np.median(z[ok]); h=[]
        for g in (ok&(z<=k),ok&(z>k)):
            if g.sum()<400: return None
            p,r=A[g]-A[g].mean(),B[g]-B[g].mean(); d=np.sqrt((p*p).sum()*(r*r).sum()); h.append((p*r).sum()/d if d>1e-6 else 0)
        H.append(h)
    return float(np.min(H)),int(ok.sum())
Z=np.load("analysis/shared-sources/set.npz")
for n in sys.argv[1:]:
    P,M=prep(Z[n]); top=[]
    for x in run(P,M,n):
        if all(np.hypot(x[1][0]-y[1][0],x[1][1]-y[1][1])>30 or np.hypot(x[2][0]-y[2][0],x[2][1]-y[2][1])>30 for y in top): top.append(x)
        if len(top)==25: break
    R=[refine(P,x) for x in top]; b=max(range(min(5,len(R))),key=lambda i:R[i][1]); w=[(lambda r:wide(P,M,r[2],r[3],r[4],r[5],r[6]))(r) for r in R]; riv=[w[i][0] for i in range(len(R)) if i!=b and w[i]]; r=R[b]
    k=w[b]; print(f"{n:26s} {r[2]} at {r[3]} turned {r[4]} mirrored {r[5]} size {r[6]} ring {r[1]:.2f} |",("lower half %.2f over %d pixels"%k if k else "too little common area apart from itself"),"| rivals highest %.2f of %d |"%(max(riv) if riv else 0,len(riv)),"PASS" if k and k[0]>=.3 and k[0]>max(riv) else "fails","| best rival",max(((round(w[i][0],2),R[i][2],R[i][3],R[i][4],R[i][5],R[i][6]) for i in range(len(R)) if i!=b and w[i]),default=None),flush=True)
