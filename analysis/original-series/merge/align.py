"""Line up 7a with the start of 7b by colour. Run: nice python3 -I analysis/original-series/merge/align.py > analysis/original-series/merge/align.txt
Best path through both runs in order. A pair of the same pixel costs by its colour difference; a video with no partner costs a fixed amount.
The costs are log odds: chance of that difference for one pixel saved twice (learnt from the pairs, repeated until steady) against two unrelated opening videos."""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+"/../parts")
from common import *
R,_=load(); J=[r for r in R if r["season"]==7]; A,B=J[:270],J[270:]
xa=np.array([r["rgb"] for r in A],float); xb=np.array([r["rgb"] for r in B],float)
E=np.array([0,.5,2,4,8,16,32,64,500]); K=len(E)-1
def bins(a,b): return np.clip(np.digitize(np.sqrt(((a[:,None]-b[None])**2).sum(2)),E)-1,0,K-1)
def path(D,llr,skip):
    n,m=D.shape; S=llr[D]; M=np.zeros((n+1,m+1)); T=np.zeros((n+1,m+1),np.int8); M[:,0]=skip*np.arange(n+1); M[0]=skip*np.arange(m+1); T[:,0]=1; T[0]=2
    for i in range(1,n+1):
        for j in range(1,m+1): v=(M[i-1,j-1]+S[i-1,j-1],M[i-1,j]+skip,M[i,j-1]+skip); k=int(np.argmax(v)); T[i,j]=k; M[i,j]=v[k]
    j=int(np.argmax(M[n])); best=M[n,j]; i=n; end=j; o=[]
    while i or j:
        t=T[i,j]; o.append((i-1 if t!=2 else -1,j-1 if t!=1 else -1)); i-=t!=2; j-=t!=1
    return best,end,o[::-1]
def fit(xa,xb,L=400,show=False):
    D=bins(xa,xb[:L]); bg=np.bincount(D.ravel(),minlength=K)+1.; bg/=bg.sum(); p=np.array([.5,.15,.1,.1,.05,.04,.03,.03]); skip=np.log(.12)
    for it in range(8):
        s,end,o=path(D,np.log(p/bg),skip); q=[D[i,j] for i,j in o if i>=0 and j>=0]; h=np.bincount(q,minlength=K)+.5; p=h/h.sum(); f=len(q)/len(o); skip=np.log(max(1e-3,(1-f)/2/max(f,.05)))
    return s,end,o,p,bg,skip
if __name__=="__main__":
    s,end,o,p,bg,skip=fit(xa,xb); m=[(i,j) for i,j in o if i>=0 and j>=0]; na,nb=len(xa),end; print(f"score {s:.0f}. 7a's {na} videos cover the first {nb} of 7b. Paired {len(m)}; only in 7a {na-len(m)}; only in 7b {nb-len(m)}; together {len(o)} pixels")
    print("colour difference of the pairs (upper edges",E[1:],"):",np.bincount([bins(xa[[i]],xb[[j]])[0,0] for i,j in m],minlength=K),"; unrelated share",bg.round(3))
    print(f"pixels lost by both, if losses are unrelated: {na*nb/len(m)-len(o):.0f}; whole opening {na*nb/len(m):.0f}. 7a kept {len(m)/nb:.0%}, 7b kept {len(m)/na:.0%}")
    c=[fit(xa,xb[q:])[0] for q in range(400,len(xb)-400,250)]; print(f"control: {len(c)} later stretches of 7b, best score {max(c):.0f}, middle {np.median(c):.0f}; backwards {fit(xa[::-1],xb)[0]:.0f}")
    # out-of-order: unmatched exact uncommon colours near the path
    json.dump([(int(i),int(j)) for i,j in o],open(H+"/align.json","w"))
    N=C.Counter(tuple(r["rgb"]) for r in R); mb=dict(m); ua=[i for i,j in o if j<0]; ub=[j for i,j in o if i<0]; at={i:k for k,(i,j) in enumerate(o) if i>=0}; bt={j:k for k,(i,j) in enumerate(o) if j>=0}
    x=[(i,j,bt[j]-at[i]) for i in ua for j in ub if tuple(xa[i])==tuple(xb[j]) and N[tuple(xa[i].astype(int))]<=12]; print("unpaired but exactly the same uncommon colour (7a place, 7b place, distance apart in the merged list):",x)
    for t in range(0,len(o),100): 
        for z,r in ((0,xa),(1,xb)): pass
    print("".join("=" if i>=0 and j>=0 else "a" if j<0 else "b" for i,j in o))
