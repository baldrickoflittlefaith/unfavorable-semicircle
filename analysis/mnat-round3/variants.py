"""Writes the four variants of A, B for places 0..N-1 (32-bit overflow while the generator is filled), one file each.  Use: python3 -B variants.py N OUTFOLDER"""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from net import *
def variants(N):
    A,B,_=coefs(N); g=np.random.default_rng(0); seen={}
    for i in range(400):
        s=int(g.integers(0,M)); d=tuple(int(x) for x in (run(s,55)-A[:55].astype(object)*s-B[:55].astype(object))%M); seen.setdefault(d,s)
    o=[]
    for d,s in seen.items():
        e=list(d)
        for n in range(55,N): e.append((e[n-55]-e[n-34])%M)
        o.append((A,(B+np.array(e,dtype=np.int64))%M))
        x=run(s,N); q=(A.astype(object)*s+o[-1][1].astype(object))%M; bad=int(((q-x)%M>1).sum()); print("variant of start",s,": places that differ from the generator itself:",bad,file=sys.stderr)
    return o
if __name__=="__main__":
    for i,(A,B) in enumerate(variants(int(sys.argv[1]))): open(f"{sys.argv[2]}/AB{i}.txt","w").write("\n".join(f"{a} {b}" for a,b in zip(A,B)))
