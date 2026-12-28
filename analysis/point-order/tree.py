"""Question 2: read the tree out of the order itself. Each run of points is cut where fewest points end up on the wrong side.  Usage: tree.py NAME ..."""
import sys; sys.path.insert(0,"analysis/point-order")
from orders import *
def cut(Q):
    """best (wrong share, axis, direction, moment, level) for a run of points"""
    n=len(Q); st=max(1,n//4000); T=Q[::st]; m=len(T); best=(8.,)
    for a in range(3):
        x=T[:,a]; lv=np.unique(np.quantile(x,np.linspace(.02,.98,49)))
        for v in lv:
            up=np.cumsum(x>v); k=np.arange(1,m+1); tot=up[-1]
            w=up+(m-k)-(tot-up)          # first part low, second part high: wrong = highs before + lows after
            small=np.minimum(k,m-k); bad5=small<.05*m
            for d,y in ((1,w),(-1,m-w)):
                y=np.where(bad5,9.,y/np.maximum(small,1)); i=int(y.argmin()); e=y[i]
                if e<best[0]: best=(float(e),a,d,(i+1)*st,float(v))
    return best
def fine(Q,b):
    """same cut, exact moment and level using every point"""
    e,a,d,i,v=b; x=Q[:,a]; n=len(x); L=np.unique(np.concatenate([x[max(0,i-300):i+300],[v]])); L=L[np.abs(L-v)<.05*np.ptp(x)+3]; L=L[::max(1,len(L)//60)]; best=b
    for v in L:
        up=np.cumsum(x>v); w=up+(n-np.arange(1,n+1))-(up[-1]-up); w=w if d>0 else n-w; k=np.arange(1,n+1); sm=np.minimum(k,n-k); w=np.where(sm<.05*n,9.,w/np.maximum(sm,1)); j=int(w.argmin())
        if w[j]<best[0]: best=(float(w[j]),a,d,j+1,float(v))
    return best
def grow(Q,lo,hi,t0,N,path,depth,out):
    n=len(Q)
    if n<500 or depth==0: return
    b=cut(Q)
    if len(b)>1: b=fine(Q,b)
    e,a,d,i,v=b; p=(v-lo[a])/(hi[a]-lo[a]); out.append((path or "all",n,t0/N,e,"+-"[d<0]+"abc"[a],i/n,p,v,(hi-lo).round(1).tolist()))
    if e>.3: return
    h1,l2=hi.copy(),lo.copy(); h1[a]=v; l2[a]=v
    A,B=((lo,h1),(l2,hi)) if d>0 else ((l2,hi),(lo,h1))
    grow(Q[:i],*A,t0,N,path+"0",depth-1,out); grow(Q[i:],*B,t0+i,N,path+"1",depth-1,out)
if __name__=="__main__":
    for n in sys.argv[1:]:
        P=load(n); fr=np.eye(3)
        if n.startswith("locus"): G=np.load("analysis/locus-grid/work/G.npy"); G=G/np.linalg.norm(G,axis=1)[:,None]; u,_,v=np.linalg.svd(G); fr=u@v
        Q=P@fr.T; lo,hi=np.percentile(Q,[.02,99.98],0); out=[]; grow(Q,lo,hi,0,len(Q),"",7,out)
        print("\n%s: %d points, extent %s to %s"%(n,len(Q),lo.round(1).tolist(),hi.round(1).tolist()))
        out.sort(key=lambda x:(len(x[0]) if x[0]!="all" else 0,x[2]))
        for x in out[:63]: print("  part %-6s %7d points from %.4f | wrong side %.4f | cut %s | share before %.4f | place in box %.3f (level %.1f) box %s"%x)
        for D in (2,4,7):
            g=[x for x in out if x[3]<.05 and (0 if x[0]=="all" else len(x[0]))<D]; f=np.array([x[5] for x in g]); p=np.array([x[6] for x in g]); print("  first %d cuts deep: %d clean of %d | median |share-0.5| %.4f | median |place-0.5| %.4f"%(D,len(g),sum((0 if x[0]=="all" else len(x[0]))<D for x in out),np.median(abs(f-.5)),np.median(abs(p-.5))))
        print("  axes by depth:",{D:"  ".join("%s %d"%(k,sum(1 for x in out if (0 if x[0]=="all" else len(x[0]))==D and x[4]==k and x[3]<.05)) for k in sorted({x[4] for x in out if (0 if x[0]=="all" else len(x[0]))==D and x[3]<.05})) for D in range(7)})
