"""Test 1: is DUAL dithered between its layers? One point for each corner, three corners a triangle. The marks are in CHECKS.txt.   $P $R/t1_dither.py > $R/t1.txt"""
import os,sys; O=os.environ["OLDWORK"]; sys.argv[1:]=[O+"/dualfaces"]; sys.path.insert(0,"analysis/dual-solid"); from work import *; from scipy.spatial import cKDTree; from scipy import ndimage as nd
C=5
def loose(T,R=4.):
    P=T.reshape(-1,3); t=cKDTree(P); n=t.query_ball_point(P,R,return_length=True)-1; g=T[:,:,None]-T[:,None]; own=((g**2).sum(-1)<=R*R).sum(2).reshape(-1)-1; m=n-own; k=m<4
    return np.median(m),k.mean(),k.reshape(-1,3).all(1).mean()
def groups(M):
    "for every square: the depth groups of its triangles. -> rows (square, triangles, mean depth, spread), groups in the square"
    q=np.floor(M[:,:2]/C).astype(int)+2; k=q[:,0]*100+q[:,1]; o=np.lexsort((M[:,2],k)); k,z=k[o],M[o,2]; cut=np.r_[True,(np.diff(k)!=0)|(np.diff(z)>5)]; g=np.cumsum(cut)-1; n=np.bincount(g); m=np.bincount(g,z)/n; s=np.sqrt(np.maximum(np.bincount(g,z*z)/n-m*m,0)); sq=k[cut]; u,i,c=np.unique(sq,return_inverse=True,return_counts=True); return sq,n,m,s,c[i],o,g
def sheets(T,only=None):
    M=T.mean(1); sq,n,m,s,c,o,g=groups(M); ok=(n>=4)&(s<1.5); D={}
    for a,b in zip(sq,m): D.setdefault(int(a),[]).append(b)
    inner=np.array([all(any(abs(z-y)<=5 for y in D.get(int(a)+i*100+j,())) for i in(-1,0,1) for j in(-1,0,1)) for a,z in zip(sq,m)]); k=ok&inner
    if only is not None: k&=np.isin(sq,only)
    r=lambda w:(int((k&w).sum()),float(np.median(n[k&w])) if (k&w).sum() else np.nan,np.quantile(n[k&w],[.1,.25,.75,.9]).round(1).tolist() if (k&w).sum() else None)
    a,b=r(c<=2),r(c>=3); return a,b,b[1]/a[1]
def scatter(T,share,step,rng):
    "OURS: in a share of the squares the front sheet is split half and half between its depth and `step` levels behind"
    M=T.mean(1); sq,n,m,s,c,o,g=groups(M); first=np.r_[True,np.diff(sq)!=0]; f=np.flatnonzero(first&(n>=4)&(s<1.5)); pick=np.zeros(len(n),bool); pick[f[rng.random(len(f))<share]]=1; w=np.zeros(len(M),bool); w[o]=pick[g]; w&=rng.random(len(M))<.5; Y=T.copy(); Y[w,:,2]+=step; return Y,np.unique(sq[pick]),w.mean()
A=tris(O+"/dualfaces"); B=np.load(O+"/dualsolid/ctlB.npy").astype(float); rng=np.random.default_rng(1); print("DUAL",A.shape,"control B (ours: Blender's list of DUAL's solid, through our video)",B.shape)
G=(A[:,:,2].min(),A[:,:,2].max())
def say(n,T,only=None):
    m,a,b=loose(T); x,y,r=sheets(T); print(f"{n:62s} loose points {100*a:.3f}% loose triangles {100*b:.3f}% (other points within 4: {m:.0f}) | sheets, 1-2 groups: {x[0]} of {x[1]:.0f} triangles {x[2]}; 3 or more: {y[0]} of {y[1]:.0f} {y[2]}; ratio {r:.2f}",end="")
    if only is not None: z=sheets(T,only); q=z[1]; w=z[0]; print(f" | the scattered squares alone: {q[0]} sheets of {q[1]:.0f}, against {x[1]:.0f}: {q[1]/x[1]:.2f}",end="")
    print(flush=True)
say("DUAL",A); say("DUAL, first half of the list",A[:len(A)//2]); say("DUAL, second half",A[len(A)//2:]); say("CONTROL B, not scattered",B)
for nme,T in (("CONTROL B",B),("DUAL itself",A)):
    for sh in (.1,.3): Y,q,w=scatter(T,sh,22,rng); say(f"{nme}, front of {sh:.0%} of squares scattered by us ({w:.1%} moved)",Y,q)
    for sh in (.01,.05): Y=T.copy(); w=rng.random(len(T))<sh; Y[w]+=np.array([0,0,1])*(rng.uniform(*G,w.sum())-Y[w,:,2].mean(1))[:,None,None]; say(f"{nme}, {sh:.0%} of triangles thrown to any depth by us",Y)
    q=np.random.default_rng(2).permutation(len(T)); L=np.clip(np.round((T.mean(1)[:,2]-16)/22),0,3); w=rng.random(len(T))<.05; Y=T.copy(); Y[w,:,2]+=22*np.where(L[w]>0,-1,1)[:,None]; say(f"{nme}, 5% moved one layer (22 levels) by us",Y)
