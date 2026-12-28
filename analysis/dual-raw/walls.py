# usage: python walls.py > walls.txt        marks and sizes: CHECKS.txt, 1
import sys; sys.path.insert(0,"analysis/dual-raw")
from rawdual import *
from scipy.spatial import cKDTree
V=U+np.random.default_rng(0).uniform(-.5,.5,U.shape); r=np.random.default_rng(1).choice(len(V),30000,replace=False); full=256/np.ptp(U,axis=0).max()
print("%d different points, sides %s, %.2f times to make the longest side 256"%(len(U),np.ptp(U,axis=0).tolist(),full))
def normals(X,Y,R):
    """neighbours chosen in X, directions measured in Y"""
    T=cKDTree(X); N=[]; full=0
    for s in range(0,len(r),1000):
        for i in T.query_ball_point(X[r[s:s+1000]],R):
            if len(i)<25: continue
            full+=1; q=Y[i]-Y[i].mean(0); w,e=np.linalg.eigh(q.T@q/len(i))
            if w[0]<.25*w[1]: N.append(e[:,0])
    return np.abs(np.array(N).reshape(-1,3)),full
def show(l,X,Y,R,mark=False):
    A,f=normals(X,Y,R); m=len(A); fc,sd=(A>c15).mean(0),(A<s15).mean(0); t=fc+sd
    print("%-34s clear surface %.2f (%5d) | facing, side-on, together: %s | blue: middle tilt of surfaces from upright %.0f degrees"%(l,m/len(r),m,", ".join("%s %.2f %.2f %.2f"%(c,x,y,z) for c,x,y,z in zip(AX,fc,sd,t)),np.degrees(np.median(np.arcsin(A[:,2][A[:,2]<.9])))),flush=True)
    return [t[a]>=.5 and t[a]>=max(t[b] for b in range(3) if b!=a)+.2 and fc[a]>=.01 and sd[a]>=.4 for a in range(3)] if mark else None
print("MAIN (as for every other shape)"); ok=np.array([show("  patch %g of 256"%R,V*full,V*full,R,True) for R in (7,9,12)]).sum(0); print("  ANSWER:","YES along "+AX[int(ok.argmax())] if ok.max()>=2 else "NO"," (sizes passed, red green blue: %s)"%ok.tolist())
print("BESIDE IT")
for l,L in (("old number",(7,9,12)),("same bulk",(7/BULK,9/BULK,12/BULK)),("small",(3,4)),("big",(18,25,35))):
    for R in L: show("  raw %.1f, %s"%(R,l),V,V,R)
W=V*K+C
for R in (7,9,12): show("  old patches %d, raw directions"%R,W,V,R)
for R in (7,9,12): show("  old patches %d, old directions"%R,W,W,R)
g=np.random.default_rng(5).normal(size=(200000,3)); g/=np.linalg.norm(g,axis=1)[:,None]; q=g/K; q/=np.linalg.norm(q,axis=1)[:,None]; print("a random smooth shape: side-on to blue %.2f; the same after the stretching %.2f"%((np.abs(g[:,2])<s15).mean(),(np.abs(q[:,2])<s15).mean()))
