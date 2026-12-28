"""M5, M6: DUAL's triangles on a chain's list in rising order.  PYTHON -B match.py WORK OLDWORK DATA NAME@chain ...   Every 1st triangle is used; reach 1.0 box of depth 8"""
from work import *; import numba as nb; from scipy.spatial import cKDTree; from score import load, body; import rule
R0=1/256
@nb.njit
def lis(ptr,idx,dist,N,M):
    """longest chain, one candidate a triangle, strictly rising; nearer ones first when equal"""
    tv=np.zeros(M+2); ti=np.full(M+2,-1,np.int64); cp=np.empty(len(idx),np.int64); bv=np.empty(len(idx))
    for i in range(N):
        for u in range(ptr[i],ptr[i+1]):
            b=0.; q=-1; k=idx[u]
            while k>0:
                if tv[k]>b: b=tv[k]; q=ti[k]
                k-=k&-k
            bv[u]=b+1-1e-7*dist[u]; cp[u]=q
        for u in range(ptr[i],ptr[i+1]):
            k=idx[u]+1
            while k<M+2:
                if tv[k]<bv[u]: tv[k]=bv[u]; ti[k]=u
                k+=k&-k
    b=0.; q=-1; k=M+1
    while k>0:
        if tv[k]>b: b=tv[k]; q=ti[k]
        k-=k&-k
    out=[]
    while q>=0: out.append(q); q=cp[q]
    return np.array(out[::-1],dtype=np.int64)
def near(m,c):
    t=cKDTree(c); L=t.query_ball_point(m,R0); p=np.r_[0,np.cumsum([len(x) for x in L])]; i=np.fromiter((j for x in L for j in x),np.int64,p[-1]); w=np.repeat(np.arange(len(m)),np.diff(p)); return p,i,w,np.linalg.norm(m[w]-c[i],axis=1)/R0
def placed(m,c,order,pre):
    p,i,w,d=pre; r=np.empty(len(c),np.int64); r[order]=np.arange(len(c)); o=lis(p,r[i],d,len(m),len(c)); return w[o],i[o]
PM=((0,1,2),(1,2,0),(2,0,1),(0,2,1),(2,1,0),(1,0,2))
def corners(X,Y,H):
    X=X-X.mean(1,keepdims=True); Y=Y-Y.mean(1,keepdims=True); return [round(float((X[H]*Y[H][:,list(p)]).sum()/np.sqrt((X[H]**2).sum()*(Y[H]**2).sum())),3) for p in PM]
def orders(c,n=8):
    q=(np.clip(c,0,.999999)*2**n).astype(np.int64); k=np.zeros(len(c),np.int64)
    for b in range(n-1,-1,-1):
        for a in range(3): k=k*2+(q[:,a]>>b&1)
    return {"halving":np.argsort(k,kind="stable"),"rows":np.lexsort((q[:,2],q[:,1],q[:,0]))}
if __name__=="__main__":
    W,O,data=sys.argv[1:4]; X=unit(tris(data) if os.path.isdir(data) else tris(W,data)); X=X[:body(X.mean(1),8)]; m=X.mean(1)
    for f in sys.argv[4:]:
        f,_,way=f.partition("!"); V,T,S=load(f"{O}/{f}.npz")
        if way: z=np.load(f"{O}/{f}.npz"); L=z["L"].copy(); b=np.r_[0,np.cumsum(S)[:-1]]; L=np.concatenate([L[a:a+k][::-1] if way=="last" else np.r_[L[a],L[a+1:a+k][::-1]] for a,k in zip(b,S)]); from score import stl; T=stl(L,S); f+="!"+way; c=V[T].mean(1); k=body(c,8); c,T=c[:k],T[:k]; pre=near(m,c); a=(np.diff(pre[0])>0).mean(); w,i=placed(m,c,np.arange(k),pre); s=len(w)/len(m); Y=V[T[i]]; H=m[w][:,0]>=.5; o={n:len(placed(m,c,v,pre)[0])/len(m) for n,v in orders(c).items()}; rng=np.random.default_rng(0); o["shuffled"]=len(placed(m,c,rng.permutation(k),pre)[0])/len(m)
        print("%-34s %7d | a triangle in reach %.3f | placed %.4f; first half %.4f, second %.4f | same triangles, other order: %s | corners 123 231 312 132 321 213: first"%(f,k,a,s,(~H).sum()/(m[:,0]<.5).sum(),H.sum()/(m[:,0]>=.5).sum()," ".join("%s %.4f"%x for x in o.items())),corners(X[w],Y,~H),"second",corners(X[w],Y,H)); b=np.r_[0,np.cumsum(S-2)]; four=S==4; A=np.isin(i,b[:-1][four]); B=np.isin(i,b[:-1][four]+1); Z=np.isin(i,b[:-1][S==3]); print("      squares' first triangle",corners(X[w],Y,A),"their second",corners(X[w],Y,B),"three-cornered faces",corners(X[w],Y,Z),flush=True)
