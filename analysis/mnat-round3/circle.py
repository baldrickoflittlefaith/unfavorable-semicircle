"""Order of Q unnamed values on a circle from x(n)=x(n-55)-x(n-34), with the places kept evenly spread (so that 'all at one point' is not a solution).  Restarts in blocks."""
import sys; sys.path.insert(0,"analysis/mnat-round3"); import numpy as np; from net import run,M
g=np.random.default_rng(7)
def tri(v,i,j): t=np.arange(max(i,j),len(v)); k=(v[t]>=0)&(v[t-i]>=0)&(v[t-j]>=0); t=t[k]; return v[t],v[t-i],v[t-j]
def solve(T,Q,starts=400,it=60):
    a,b,c=T; n=len(a); import scipy.sparse as sp; o=np.arange(n); A,B,C=(sp.csr_matrix((np.ones(n,np.float32),(q,o)),(Q,n)) for q in (a,b,c)); W=np.exp(2j*np.pi*np.arange(Q)/Q).astype(np.complex64); best=(0,None)
    for _ in range(starts//50):
        p=np.array([g.permutation(Q) for _ in range(50)]).T; x=W[p]
        for i in range(it):
            xa,xb,xc=x[a],x[b],x[c]; m=(xa*xb.conj()*xc).sum(0); m/=np.abs(m)+1e-6; y=A@(xb*xc.conj()*m)+C@(xb*xa.conj()*m)+B@(xa*xc*m.conj()); y+=.0*x; r=np.argsort(np.argsort(np.angle(y),0),0); x=W[r]
        s=np.abs((x[a]*x[b].conj()*x[c]).sum(0))/np.sqrt(n); j=s.argmax()
        if s[j]>best[0]: best=(float(s[j]),np.angle(x[:,j])/(2*np.pi)*Q%Q)
    return best
if __name__=="__main__":
    import csv; l=np.load(sys.argv[1])["label"]; num=[int(r["depth_number"]) for r in csv.DictReader(open("analysis/depth/clips.tsv"),delimiter="\t") if r["file"]=="long"]; v=np.full(max(num)+1,-1); v[num]=l; Q=100
    f=(run(987654321,len(v))*Q//M).astype(int); f=g.permutation(Q)[f]; f[v<0]=-1; T=tri(f,55,34); s,p=solve(T,Q); print("planted: triples",len(T[0]),"arrow",round(s,1),"of",round(len(T[0])**.5,1),flush=True)
    T=tri(v,55,34); s,p=solve(T,Q,2000); print("DEPTH 55, 34: arrow",round(s,1),"of",round(len(T[0])**.5,1),flush=True)
    for i,j in ((54,34),(55,33),(34,55),(47,20)): print("  distances",i,j,"arrow",round(solve(tri(v,i,j),Q,400)[0],1),flush=True)
