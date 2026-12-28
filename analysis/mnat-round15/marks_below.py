"""The marks under the bars of BELT and RATE.   PY -B analysis/mnat-round15/marks_below.py WORK > analysis/mnat-round15/marks_below.txt     WORK holds belt, rate and brother .y.npy from analysis/sn-bars/extract.py; marks in CHECKS.txt, 3"""
import sys,glob,re,numpy as np; from scipy.cluster.vq import kmeans2; from scipy.spatial import cKDTree
W=sys.argv[1]; K=35; rng=np.random.default_rng(0); text=re.sub(r"\s+"," "," ".join(open(p).read() for p in sorted(glob.glob("wiki/pages/**/*.md",recursive=True)))).lower(); sig=[c for c,_ in __import__("collections").Counter(text).most_common(K)]; text=np.array([sig.index(c) for c in text if c in sig])
def link(x,y): h=np.histogram2d(x,y,bins=(K,K),range=((0,K),(0,K)))[0]; e=h.sum(1)[:,None]*h.sum(0)/h.sum(); m=e>0; return ((h-e)[m]**2/e[m]).sum()/((h.sum(1)>0).sum()-1)/((h.sum(0)>0).sum()-1)
links=lambda a:" ".join(f"{np.mean([link(a[:,p],a[:,p+g]) for p in range(1,9-g)]):.2f}" for g in(1,2,3,4,5))
def middle(P): r=P[:,:,45:].mean((1,2)); return r
for n in("brother","rate","belt"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=np.asarray(y[:,37:50,:30],np.float32)/64; row=s.mean((0,2)); 
    base=np.median(np.asarray(y[:,37:50,40:50],np.float32).reshape(len(y),-1)/64,1); on=s[:,2:4]>60; Wd=np.where(on.any((1,2)),30-np.argmax(on.any(1)[:,::-1],1),0); mk=s[:,2:4,:].max((1,2)) ; h=s[:,2:4,0:8].mean((1,2))-base
    print(f"\n{n}: {len(y)} sets of bars | marks over the ground, first 8 columns, levels: 10% {np.quantile(h,.1):.0f}, middle {np.median(h):.0f}; over 20 levels in {(h>20).mean():.3f} | width of the first line {np.bincount(Wd,minlength=31)[:31].tolist()}")
    bars=(np.asarray(y[:,:38,:],np.float32)/64>127).sum(1).astype(np.float32); m=min(len(y),20000); i=rng.permutation(len(y))[:m]; q=s[i][:,2:4,:20].reshape(m,-1); d,j=cKDTree(bars[i]).query(bars[i],k=2); r=np.corrcoef(q.ravel(),q[j[:,1]].ravel())[0,1]; r0=np.corrcoef(q.ravel(),q[rng.permutation(m)].ravel())[0,1]; print(f"   likeness of the marks to those of the set with the most similar bars {r:.3f}; to a random set {r0:.3f}")
    ok=(Wd>=18)&(Wd<=20)&~(s[:,5:7]>60).any((1,2)); f=s[ok][:,2:4,:20]; c=np.stack([f[:,0,0::2],f[:,0,1::2],f[:,1,0::2],f[:,1,1::2]],-1); v=c[:,1:9].reshape(-1,4); t=v[rng.permutation(len(v))[:30000]]
    if n=="brother": cen=min((kmeans2(t,K,minit="++",seed=z,iter=40) for z in range(8)),key=lambda q:((t-q[0][q[1]])**2).sum())[0]; cen0=cen
    else: cen=kmeans2(t,cen0.copy(),minit="matrix",iter=40)[0]
    a=((c[:,:,None]-cen)**2).sum(-1).argmin(-1); rest=c-cen[a]; print(f"   one full line: {ok.sum()} sets | distance of a cell from its group: middle {np.median(np.linalg.norm(rest,axis=-1)):.1f}, distance between nearest groups {np.median(cKDTree(cen).query(cen,k=2)[0][:,1]):.1f} levels"); print("   link between cells 1 to 5 apart: marks", links(a),end="",flush=True)
    M=len(a); T=text[:M*10*(len(text)//(M*10) or 1)]; T=np.resize(text,M*10).reshape(M,10); g=cen[T]+rest[rng.permutation(M)]; e=((g[:,:,None]-cen)**2).sum(-1).argmin(-1); print(" | English in the same cells",links(e),f"(signs kept {(e==T).mean():.2f}) | cells in random order",links(np.stack([rng.permutation(a[:,p]) for p in range(10)],1)))
    def back(A,B):
        "lines of A that stand in B with at most two of the eight middle cells different; the same number is not counted when A is B"
        A,B=A[:,1:9],B[:,1:9]; hit=np.zeros(len(A),bool); same=A is B or (len(A)==len(B) and (A==B).all())
        for u in __import__("itertools").combinations(range(8),4):
            p=K**np.arange(4); ka,kb=A[:,u]@p,B[:,u]@p; o=np.argsort(kb,kind="stable"); lo,hi=np.searchsorted(kb[o],ka),np.searchsorted(kb[o],ka,"right")
            for z in range(0,12):
                w=np.flatnonzero((lo+z<hi)&~hit); 
                if not len(w): break
                x=o[lo[w]+z]; good=((A[w]!=B[x]).sum(1)<=2)&((w!=x)|(not same)); hit[w[good]]=1
        return hit
    b=back(a,a); g=cen[a]+rest[rng.permutation(M)]; a2=((g[:,:,None]-cen)**2).sum(-1).argmin(-1); sh=np.stack([rng.permutation(a[:,p]) for p in range(10)],1); print(f"   lines that return with at most 2 of 8 cells different: {b.sum()} of {M}; cells shuffled {back(sh,sh).sum()}; control, the same lines with other remainders, found {back(a2,a).mean():.3f}",flush=True)
