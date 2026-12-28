import sys; sys.path.insert(0,"analysis/mnat-round3"); import lossy as l,numpy as np
from lossy import *
K=np.array([k[0] for k in KEY]); C=[h for h,k in enumerate(KEY) if k[1:]==(55,34)]; full=WT.copy(); g=l.g
def both(F,name,lab):
    l.WT=np.where(K[:,None]>=.1,full,0); a=look(F,name+" | 10% lost or more",lab); j=lab.index("letter"); f=cen(F[[j]])[0]; n=len(f); P=np.zeros((I0,J0))
    for i in range(1,I0):
        for m in range(1,J0):
            if i==m: continue
            q=max(i,m); x=f[q:]*f[q-i:n-i].conj()*f[q-m:n-m]; P[i,m]=abs(x.sum())**2/max((np.abs(x)>0).sum(),30)-1
    v=full[C]@P.ravel(); print("      letters at 55 and 34:",[(KEY[c][0],round(float(x),1)) for c,x in zip(C,v)],flush=True)
if __name__=="__main__":
    for q in (.15,.3,.45): both(made(7000,1,q,[36],99),f"planted, letters, {q}",["letter"])
    both(made(7000,4,.3,[1000000,36],7),"planted, 4 numbers, 0.3",["title","letter"]); both(made(7000,3,.3,[1000000,36],7),"planted, 3 numbers, 0.3",["title","letter"])
    z=np.load("analysis/layout/tab.npz"); s=z["season"]; w=np.array([AL.find(x) if len(x)==1 else -1 for x in z["ch"]]); an=lambda v,ok:np.where(ok,e(v),0)
    T=an((z["num"]+.5)/1e6,z["num"]>=0); L=an((w+.5)/36,w>=0); ok=z["depth"]>12; X=an((z["dx"]+.5)/50,ok); Y=an((z["dy"]+.5)/50,ok)
    for k in (3,4,5,7,8,11,13,14,16,6,9,10,17):
        i=np.flatnonzero(s==k)
        if k==7: i=i[270:]
        F=np.array([T,X,Y,L])[:,i]; both(F,f"season {k}",["title","column","row","letter"])
        if k in (4,16): both(shuf(F),f"season {k} exchanged",["title","column","row","letter"])
