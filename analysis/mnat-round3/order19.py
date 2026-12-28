"""MUL and CAB: which order of the 19 sounds makes them the output of one .NET generator?  Hill climbing on the length of the mean arrow at 55 and 34; the same at 20 other pairs of distances as control."""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from seqs import *
g=np.random.default_rng(1); S=seqs(); Q=19
def tri(v,i,j): t=np.arange(max(i,j),len(v)); k=(v[t]>=0)&(v[t-i]>=0)&(v[t-j]>=0); t=t[k]; return v[t],v[t-i],v[t-j]
def cube(v,i,j): a,b,c=tri(v,i,j); T=np.zeros((Q,Q,Q)); np.add.at(T,(a,b,c),1); return T
def climb(T,n,rest=12):
    W=np.exp(2j*np.pi*np.arange(Q)/Q); best=(0,None)
    f=lambda p:abs(np.einsum("abc,a,b,c->",T,W[p],W[p].conj(),W[p],optimize=True))/np.sqrt(n)
    for _ in range(rest):
        p=g.permutation(Q); x=f(p); go=True
        while go:
            go=False
            for a in range(Q):
                for b in range(a+1,Q):
                    q=p.copy(); q[[a,b]]=q[[b,a]]; y=f(q)
                    if y>x+1e-9: p,x,go=q,y,True
        if x>best[0]: best=(x,p.copy())
    return best
for nm in ("MUL","CAB"):
    v=np.where(S[nm]>=0,S[nm]-10,-1); T=cube(v,55,34); n=T.sum(); x,p=climb(T,n); let="eeeeqcusnnuscesq_es"; o=np.argsort(p)
    ctl=[climb(cube(v,i,j),cube(v,i,j).sum(),3)[0] for i,j in ((54,34),(55,33),(47,20),(60,31),(40,12),(34,55))]
    print(nm,"triples",int(n),"arrow",round(x,1),"of at most",round(n**.5,1),"; other distances:",[round(c,1) for c in ctl],"\n   order round the circle","".join("ABCDEFGHIJKLMNOPQRS"[a] for a in o),"=","".join(let[a] for a in o),flush=True)
