"""Step 1: where do the wrong pairs of the present programs come from? diagnose.py [none|brill] LOSS... Design set."""
from present import *
import numba as nb,time
order=sys.argv[1]; L=[float(v) for v in sys.argv[2:]]
@nb.njit(cache=False)
def cost(y,p,W,pen):
    """the old program's own cost of a given layout (4 rows above, 0.6 a row, sides 0.3, cap 6, nothing above 3)"""
    n=len(y); at=np.full(p[-1]+1,-1); c=0.
    for i in range(n):
        k=p[i]-p[i-1]-1 if i else 0; c+=pen[min(k,12)] if k else 0.
        w=0.; t=np.zeros(3); wr=1.
        for r in range(1,5):
            for d in (-1,0,1):
                q=p[i]-r*W+d
                if q<0 or at[q]<0: continue
                ww=wr*(.3 if d else 1.); w+=ww; t+=ww*y[at[q]]
            wr*=.6
        e=3.
        if w>0: e=min(6.,((y[i]-t/w)**2).sum())
        c+=e; at[p[i]]=i
    return c
def oldcost(x,p,W): v=((x-x.mean(0))**2).sum(1).mean()/2; y=(x/np.sqrt(v*.15)).astype(np.float64); q=.03; pen=np.r_[0,-np.log(q/(1-q))-np.log(1-.1)-np.arange(12)*np.log(.1)]; return cost(y,np.asarray(p,np.int64),W,pen)
def prob(x,p,W,rate,bg,rounds=8,moves=0):
    o,l,w,a=draw(x,W,gaps_of(p),D=2,bg=bg,rate=rate,moves=moves,rounds=rounds,keep=3,heat=1.); return float(l[-3:,:2].sum(1).mean()),place(*o[-1])
W=100; print('case loss | pairs within 1 (recall): new, old, new begun at the truth | nats: new found minus true | old cost: found minus true (negative: found is preferred)'); A=[]
for nm,l,x,t in sets('design',L,order=order):
    t0=time.time(); p=new(x,W); po=old(x,W); st.MODEL='deepnarrow'; bg=density(x); T=np.sort(t)-t.min(); rate=max(l,.01)
    a,_=prob(x,p,W,rate,bg); b,_=prob(x,T,W,rate,bg); c,pt=prob(x,T,W,rate,bg,rounds=14,moves=100000); s=[score(q,t,W) for q in (p,po,pt,T)]; A.append((l,)+tuple(v[1] for v in s)+(a-b,oldcost(x,po,W)-oldcost(x,T,W),c-b)+tuple(v[3] for v in s))
    print(f'{nm:7} {l:.2f} | {s[0][1]:.2f} ({s[0][3]:.2f}) {s[1][1]:.2f} ({s[1][3]:.2f}) {s[2][1]:.2f} ({s[2][3]:.2f}); true monotone {s[3][1]:.2f} | {a-b:+.0f}, settled from truth {c-b:+.0f} | {A[-1][6]:+.0f}  [{time.time()-t0:.0f}s]',flush=True)
A=np.array(A)
for l in L: v=A[A[:,0]==l]; print(f'mean at {l}: new {v[:,1].mean():.3f}, old {v[:,2].mean():.3f}, new from truth {v[:,3].mean():.3f}, true places in order found {v[:,4].mean():.3f}; true layout more probable than the found one (new) in {(v[:,5]<0).sum()} of {len(v)}, (old, cost) in {(v[:,6]>0).sum()} of {len(v)}')
