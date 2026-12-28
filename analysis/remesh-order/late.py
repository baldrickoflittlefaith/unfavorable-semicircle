"""Take the lateness of the video out of LOCUS: how much of the frame before is left in each frame, from corners sent twice.  nice PYTHON -B analysis/remesh-order/late.py WORK > analysis/remesh-order/late.txt"""
import sys; sys.path[:0]=["analysis/slim-order","analysis/remesh-order"]
import numpy as np
def table(y,o):
    """y: groups x 6 x 3, frames as sent. x(1)=x(6) and x(3)=x(4). Model: y(t) = (1-A) x(t) + A y(t-1). Then y1-y6 = A(y6 before - x1) - A(y5 - x6), y3-y4 = A(y2-y3)"""
    # noise in the frames on the right would make A too small, so both sides are multiplied by the same differences taken from the OTHER copies (o: their average, carried into this video)
    p,c,po,co=y[:-1],y[1:],o[:-1],o[1:]; ok=~np.isnan(p+c+po+co).any((1,2)); p,c,po,co=p[ok],c[ok],po[ok],co[ok]; L=np.concatenate([c[:,0]-c[:,5],c[:,2]-c[:,3]]); R=np.concatenate([p[:,5]-c[:,4],c[:,1]-c[:,2]]); Z=np.concatenate([po[:,5]-co[:,4],co[:,1]-co[:,2]])
    return np.linalg.solve(Z.T@R,Z.T@L).T
def undo(y,A):
    q=y.reshape(-1,3).copy(); x=q.copy(); g=np.linalg.inv(np.eye(3)-A); b=q[:-1]; ok=~np.isnan(b[:,0]); z=(q[1:]-b@A.T)@g.T; x[1:][ok]=z[ok]; return x.reshape(y.shape)
def late(x,A):
    q=x.reshape(-1,3).copy(); B=np.eye(3)-A
    for t in range(1,len(q)): q[t]=B@q[t]+A@q[t-1]
    return q.reshape(x.shape)
def pairs(y): return " ".join("%d-%d %.3f"%(i+1,j+1,np.sqrt(np.nanmean(((y[:,i]-y[:,j])**2).sum(1)))) for i,j in ((0,5),(2,3),(0,2),(1,4),(0,1),(1,2)))
if __name__=="__main__":
    from locus import groups,raw,turn
    W=sys.argv[1]; np.set_printoptions(precision=3,suppress=True); G=[np.concatenate([groups(raw(f"series/locus-{2*k+e}"),1) for e in (0,1)]).astype(np.float64) for k in range(8)]; M=[np.nanmean(g,1) for g in G]; Z=np.load(W+"/locus.npz"); ORD=[0,4,2,3,1,5]; K=[turn(M[0],m) for m in M]; mir=[np.linalg.det(k[0])<0 for k in K]
    fwd=lambda g,k:((g-K[k][2])@K[k][0]+K[k][1])[:,ORD if mir[k] else slice(None)]; bwd=lambda g,k:(g[:,ORD if mir[k] else slice(None)]-K[k][1])@K[k][0].T+K[k][2]
    def others(G): S=np.stack([fwd(g,k).astype(np.float32) for k,g in enumerate(G)]); s=np.nansum(S,0); n=(~np.isnan(S)).sum(0); return [bwd((s-np.nan_to_num(S[k]))/np.maximum(n-~np.isnan(S[k]),1),k) for k in range(8)]
    O=others(G); T=[table(G[k],O[k]) for k in range(8)]; A=np.mean(T,0); print("table A (share of the frame before left in red, green, blue; rows: into), mean of eight copies\n",A,"\nspread between copies\n",np.std(T,0))
    print("copy 1 before:",pairs(G[0])); G=[undo(g,A) for g in G]; print("copy 1 after: ",pairs(G[0])); O=others(G); print("table measured again after:\n",np.mean([table(G[k],O[k]) for k in range(8)],0)); del O
    S=np.stack([fwd(g,k).astype(np.float32) for k,g in enumerate(G)])
    f=np.nanmean(S,0); print("averaged, after:",pairs(f)); four=lambda f:np.stack([(f[:,0]+f[:,5])/2,f[:,1],(f[:,2]+f[:,3])/2,f[:,4]],1)
    F=four(f); h=[four(np.nanmean(S[o],0)) for o in ([0,1,2,3],[4,5,6,7])]; d=(h[0]-h[1])/2@Z["M"].T; d=d[~np.isnan(d).any((1,2))]; m=d.mean(1); q=np.linalg.norm(m,axis=1); m=m[q<np.quantile(q,.99)]; e=(d-d.mean(1,keepdims=True)).reshape(-1,3)
    print("noise now: middle",m.std(0),"length %.3f"%(m**2).sum(1).mean()**.5,"| corner less middle",e.std(0)); np.savez(W+"/late.npz",P=(F@Z["M"].T-Z["o"]).astype(np.float32),A=Z["M"]@A@Z["M"].T,mid=np.cov(m.T),cor=np.cov(e.T)*4/3,h0=(h[0]@Z["M"].T-Z["o"]).astype(np.float32),h1=(h[1]@Z["M"].T-Z["o"]).astype(np.float32))
