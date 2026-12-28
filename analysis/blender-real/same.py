"""Question 1: does the real Remesh list corners and faces in the order remesh.py gives? Usage: same.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh"]
import numpy as np, remesh as R
W=sys.argv[1]
def names(cell,F,n):
    """a corner by its box, a face by the four boxes round it (sorted)"""
    c=(cell[:,0]*n+cell[:,1])*n+cell[:,2]; return c,np.sort(c[F],1)
def rows(a): a=np.ascontiguousarray(a); return a.reshape(len(a),-1).view([("",a.dtype)]*(a.size//len(a))).ravel()
def compare(a,b):
    """shared, only a, only b, and how many of the shared stand at the same place in the list of shared ones; and plain place-by-place"""
    ua,ub=np.unique(a),np.unique(b); s=np.intersect1d(ua,ub); x,y=a[np.isin(a,s)],b[np.isin(b,s)]; same=int((x==y).sum()) if len(x)==len(y) else -1; m=min(len(a),len(b)); return len(s),len(a)-len(x),len(b)-len(y),same,int((a[:m]==b[:m]).sum()),len(a),len(b)
def own(cell,F,n):
    """inside/outside at the grid's corners from Blender's faces: a face round a grid edge means its two ends differ. Counted along the third direction"""
    q=cell[F]; hi=q.max(1); d=(q==q[:,:1]).all(1).argmax(1); X=np.zeros((n+1,)*3,int); m=d==2; X[hi[m,0],hi[m,1],hi[m,2]+1]=1; return np.cumsum(X,2)%2==1
tot=np.zeros((3,2,2),int); rev=np.zeros(2,int)
for si,(sn,f) in enumerate(R.SHAPES.items()):
    for D in (5,6,7):
        n=2**D; S=np.load("%s/sign%d_%d.npz"%(W,si,D))["S"]; Z=np.load("%s/s%d_d%d_BLOCKS.npz"%(W,si,D)); org,side=Z["org"],float(Z["side"]); box=(org+side/2-side*.45,org+side/2+side*.45)
        look=lambda p:np.where(S[tuple(np.moveaxis(np.rint((p-org)/side*n).astype(int),-1,0))],-1.,1.)
        for mode in ("BLOCKS","SMOOTH","SHARP"):
            Z=np.load("%s/s%d_d%d_%s.npz"%(W,si,D,mode)); V,F=(Z["V"]-org)/side,Z["F"]
            if mode=="BLOCKS": cell=np.floor(V*n).astype(int); off=np.abs(V*n-cell-.5).max(); cb=cell; Fb=F
            else:       # corners move, but the faces must join the same numbers as in Blocks; then the boxes are the same
                assert len(V)==len(cb) and (F==Fb).all(); off=np.abs(V*n-cb-.5).max()
            a,A=names(cb,F,n)
            S2=own(cb,F,n); look2=lambda p:np.where(S2[tuple(np.moveaxis(np.rint((p-org)/side*n).astype(int),-1,0))],-1.,1.)
            for k,(g,lab) in enumerate(((f,"formula"),(look,"same mesh"),(look2,"own signs"))):
                Vr,Fr,_=R.remesh(g,D,"blocks",box=box); b,B=names(np.floor(Vr*n).astype(int),Fr,n); c,q=compare(a,b),compare(rows(A),rows(B)); tot[k,0]+=(c[4],c[5]); tot[k,1]+=(q[4],q[5])
                rev+=np.array([(F==Fr[:,::-1]).all(1).sum(),len(F)]) if k==2 else 0
                print("%-19s depth %d %-6s against remesh.py on the %-9s: corners %6d of Blender's %6d at the same place in the list (shared %d, only Blender %d, only copy %d; order of shared ones equal at %d) | faces %6d of %6d (shared %d, only %d / %d, order equal at %d) | furthest corner from the middle of its box %.2f box"%(sn,D,mode,lab,c[4],c[5],c[0],c[1],c[2],c[3],q[4],q[5],q[0],q[1],q[2],q[3],off),flush=True)
for k,l in enumerate(("formula","same mesh","own signs")): print("ALL 27 RUNS,",l,": corners %d of %d, faces %d of %d"%(*tot[k,0],*tot[k,1]))
print("faces listed with their corners in exactly the opposite direction to remesh.py: %d of %d"%tuple(rev))
