"B and E: does the share of dots depend on the place in a period? 2 to 64, across and down."
from neigh import *
rng=np.random.default_rng(3)
def test(m,s,ax,seed=1):
    h,w=m.shape[:2];d=(m-s)[...,3]; b=32; q=squares(h,w,seed); idx=np.arange(m.shape[ax]); best=[]
    # sum by (column or row) inside each square, so squares can be slid by whole amounts
    D=[];
    for y in range(0,h,b):
        for x in range(0,w,b):
            c=d[y:y+b,x:x+b]; D.append((q[y,x],(x if ax else y),c.sum(1-ax),c.shape[1-ax]))
    def score(p,sh):
        F=np.zeros(p);nF=np.zeros(p);T=np.zeros(p);nT=np.zeros(p)
        for (f,o,c,n),k in zip(D,sh):
            i=(np.arange(len(c))+o+k)%p
            if f: np.add.at(F,i,c);np.add.at(nF,i,n)
            else: np.add.at(T,i,c);np.add.at(nT,i,n)
        F/=np.maximum(nF,1);T/=np.maximum(nT,1); return (F*T).mean()/ (np.sqrt((F*F).mean()*(T*T).mean())+1e-12), F
    for p in range(2,65):
        r,F=score(p,np.zeros(len(D),int)); best.append((p,r,F))
    res=[]
    for p,r,F in best:
        if r<.5: continue
        z=[score(p,rng.integers(0,p,len(D)))[0] for _ in range(200)]
        if r>max(z): res.append((p,round(r,3),round(float(F.std()),4)))
    return res
if __name__=="__main__":
    for k,a in P.items():
        m=dots(a);s=smooth(m,4.); print("==",k,"lit",round(float(m[...,3].mean()),3))
        for ax,n in ((1,"across"),(0,"down")): 
            r=test(m,s,ax); r.sort(key=lambda t:-t[2]); print("   ",n,"(period, agreement of halves, swing of the share):",r[:8],flush=True)
