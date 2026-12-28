"Where in DUAL do the dark red dots of the strip and the bottom right come from?   python -B analysis/golden-stripes/place2.py PICS.npz"
from common import *
Q={"brightest":D.max(2),"green":D[...,1],"red":D[...,0],"luma":D@np.array([.299,.587,.114])}
def cen(a): return a-a.mean(1,keepdims=True)
for n,y0,y1,x0,x1 in (("top right (known: mirrored, 1152)",173,364,387,768),("strip",685,763,1,768),("bottom right",561,674,387,768)):
    ys=np.arange(y0,y1,2); xs=np.arange(x0,x1,2); q=G[ys][:,xs]; t=cen((np.abs(q-COL[1]).max(2)<=1)*1. if n[0]!="t" else (q.max(2)>24)*1.); A=(np.arange(len(ys))//8)%2==0; R=[]
    for qn,V in Q.items():
        f=V.ravel()
        for mir in (0,1):
            for dy in range(-3,4):
                for k in (range(x1-1-384,x0+384+769) if mir else range(-384,385)):
                    s=(ys+dy)[:,None]*769+((k-xs) if mir else xs+k)
                    if s.max()>=f.size: continue
                    v=cen(f[s]); c=[(t[m]*v[m]).sum()/np.sqrt((t[m]**2).sum()*(v[m]**2).sum()) for m in (A,~A)]; R.append((c[0],c[1],qn,mir,dy,k))
    a=np.array([r[0] for r in R]); b=np.array([r[1] for r in R]); print(n,"| settings",len(R))
    for i in np.argsort(-a)[:6]: print("    A %.3f  B %.3f  B beats %.4f of all places |"%(a[i],b[i],(b<b[i]).mean()),R[i][2:])
    print("    best on B:",[(round(R[i][0],3),round(R[i][1],3))+R[i][2:] for i in np.argsort(-b)[:4]])
