"""M1: the closed solid that a set of points describes. The order is not used.  PYTHON -B solid.py WORK DATA OUT WIDTH...   DATA: folder of dual-faces' frame averages, or a list NAME.npy in WORK. WIDTH: smoothing in levels"""
from work import *; import time; from scipy import ndimage as nd, fft; from scipy.spatial import cKDTree
n=512; h=SIDE/n; OFF=np.array([.21,.37,.13])            # our grid is moved against the tool's, so that no line falls on another
def grid(P): lo=np.floor(P.min(0)/h-16); s=[fft.next_fast_len(int(x),real=True) for x in np.ceil(P.max(0)/h+16)-lo]; return (lo+OFF)*h,tuple(s)
def splat(q,w,s):
    i=np.floor(q).astype(np.int64); f=(q-i).astype(np.float32); o=np.zeros(np.prod(s),np.float32)
    for c in range(8): b=np.array([c>>2&1,c>>1&1,c&1]); o+=np.bincount(np.ravel_multi_index((i+b).T,s),w*np.prod(np.where(b,f,1-f),1),len(o)).astype(np.float32)
    return o.reshape(s)
def outside(P,cube=4.):
    lo=P.min(0)-3*cube; q=((P-lo)/cube).astype(int); O=np.zeros(q.max(0)+4,bool); O[tuple(q.T)]=1; O|=False; L,_=nd.label(~O); out=L==L[0,0,0]; print("   cubes of 4: with points %d, closed in %d"%(O.sum(),(~O&~out).sum())); return nd.gaussian_filter(out.astype(np.float32),1.),lo,cube
def field(P,width,turns=10,log=True):
    org,s=grid(P); q=(P-org)/h; t=cKDTree(P); d=t.query(P,17)[0][:,-1]; A=(np.pi*d**2/16).astype(np.float32); G,lo,c=outside(P); g=np.stack([nd.map_coordinates(np.gradient(G,axis=a),((P-lo)/c-.5).T,order=1) for a in range(3)],1); N=-g/np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]
    k=[2*np.pi*fft.fftfreq(m).astype(np.float32) for m in s[:2]]+[2*np.pi*fft.rfftfreq(s[2]).astype(np.float32)]; K=[k[0][:,None,None],k[1][None,:,None],k[2][None,None,:]]; k2=K[0]**2+K[1]**2+K[2]**2; W=np.exp(-k2*(width/h)**2/2); k2[0,0,0]=1; W/=k2; W[0,0,0]=0; del k2
    # N points into the solid; the field rises inwards
    for it in range(turns+1):
        F=0
        for a in range(3): F=F-1j*K[a]*fft.rfftn(splat(q,A*N[:,a].astype(np.float32),s))
        F*=W; X=fft.irfftn(F.astype(np.complex64),s).astype(np.float32); del F
        if it==turns: break
        g=np.stack([nd.map_coordinates(X,(q+e).T,order=1)-nd.map_coordinates(X,(q-e).T,order=1) for e in np.eye(3)],1); M=g/np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]; 
        if log: print("   turn %d: directions moved by %.1f degrees (middle), turned round %.4f"%(it,np.degrees(np.median(np.arccos(np.clip((M*N).sum(1),-1,1)))),((M*N).sum(1)<0).mean()))
        N=M
    v=nd.map_coordinates(X,q.T,order=1); lev=np.median(v); g=np.linalg.norm(np.stack([nd.map_coordinates(X,(q+e).T,order=1)-nd.map_coordinates(X,(q-e).T,order=1) for e in np.eye(3)],1),axis=1)/2/h
    return X-lev,org,(v-lev)/np.maximum(g,1e-9),N
def nets(X,org):
    """surface through the zero of X: one point a cell, one square a crossed grid line (seen from outside, against the clock)"""
    S=X>0; s=np.array(X.shape); P=np.zeros(tuple(s-1)+(3,),np.float32); C=np.zeros(tuple(s-1),np.int8); Q=[]; c=[slice(0,-1)]*3
    for a in range(3):
        u,w=[(a+1)%3,(a+2)%3]; lo=[slice(None)]*3; hi=[slice(None)]*3; lo[a]=slice(0,-1); hi[a]=slice(1,None); i=np.argwhere(S[tuple(lo)]!=S[tuple(hi)]); j=i.copy(); j[:,a]+=1; x0,x1=X[tuple(i.T)],X[tuple(j.T)]; p=i.astype(np.float32); p[:,a]+=x0/(x0-x1); R=[]
        for b in ((0,0),(-1,0),(-1,-1),(0,-1)): k=i.copy(); k[:,u]+=b[0]; k[:,w]+=b[1]; np.add.at(P,tuple(k.T),p); np.add.at(C,tuple(k.T),1); R.append(np.ravel_multi_index(k.T,tuple(s-1)))
        R=np.stack(R,1); f=x0<0; R[f]=R[f][:,::-1]; Q.append(R)
    Q=np.concatenate(Q); i,q=np.unique(Q,return_inverse=True); V=P.reshape(-1,3)[i]/C.ravel()[i][:,None]; return V*h+org,q.reshape(-1,4)
def area(V,F): return np.linalg.norm(np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]),axis=1)/2
if __name__=="__main__":
    W,data,out=sys.argv[1:4]; P=tris(data) if os.path.isdir(data) else tris(W,data); T=P; P=P.reshape(-1,3); print(out,len(P),"points")
    for w in map(float,sys.argv[4:]):
        t=time.time(); X,org,d,N=field(P,w); L,m=nd.label(X>0); z=np.sort(np.bincount(L.ravel())[1:])[::-1]*h**3; V,F=nets(X,org); np.savez(f"{W}/{out}-{w:g}.npz",V=V.astype(np.float32),F=F.astype(np.int32)); a=area(V,F); c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); s=(c*N.reshape(-1,3,3).mean(1)).sum(1); big=np.linalg.norm(c,axis=1)>2
        e=V[F]; nn=np.abs(np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1])/2).sum(); print("%s width %.2f: %d squares, area %.0f, crossings expected at depth 7 8 9: %.0f %.0f %.0f | %d pieces, volumes %s | point to surface, levels: rms %.2f, 50/90/99%% %s | triangles turned outwards: all %.3f, large %.3f | sides of the box %s | %.0fs"%(out,w,len(F),a.sum(),*[nn/(SIDE/2**D)**2 for D in (7,8,9)],m,z[:6].round(0).tolist(),np.sqrt((np.clip(d,-9,9)**2).mean()),np.quantile(np.abs(d),[.5,.9,.99]).round(2),(s<0).mean(),(s<0)[big].mean(),np.ptp(V,0).round(1),time.time()-t),flush=True)
        VU=unit(V); G=F[:,::-1]; e=VU[G]; vol=(e[:,0]*np.cross(e[:,1],e[:,2])).sum()/6+(e[:,0]*np.cross(e[:,2],e[:,3])).sum()/6; print("   signed volume in the cube's axes %.4f of the cube (positive: faces look outwards)"%vol); np.savez(f"{W}/{out}-{w:g}-cube.npz",V=VU.astype(np.float32),F=G.astype(np.int32))
