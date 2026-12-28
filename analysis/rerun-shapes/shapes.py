"""Shared by tests 4, 5 and 6: every 3D shape as it is known on 24 December 2026.   shape(name) -> points (levels); mesh(name) -> corners V, faces F or None. Large inputs come from the work folders of the older studies (OLDWORK)."""
import os,sys,numpy as np
O=os.environ["OLDWORK"]; V_="viewer/composites/"; rd=lambda p:np.fromfile(V_+p+".rgb",np.uint8).reshape(-1,3).astype(float)
def quads(Q): return Q.reshape(-1,3),np.arange(Q.shape[0]*Q.shape[1]).reshape(Q.shape[:2])
def mesh(n):
    if n=="dual": z=np.load(O+"/dualsolid/D-1.5.npz"); return z["V"].astype(float),z["F"].astype(int)       # DUAL's closed solid, analysis/dual-solid
    if n=="cullet": z=np.load(O+"/culletshape/mesh.npz"); return z["X"],z["F"]                               # joined corners, analysis/cullet-shape/mesh.py
    if n=="point": z=np.load("analysis/point-page/recovered.npz"); return (z["V"]/32-.5)*z["L"]@z["R"].T+z["c"],z["f"]      # recovered larger faces
    if n=="slim":                                                                                             # recovered surface, steps smoothed as in analysis/slim-mesh/figures.py
        V=np.loadtxt("analysis/slim-mesh/corners-smoothed.csv",delimiter=",",skiprows=1)[:,1:]; return V,np.loadtxt("analysis/slim-mesh/squares.csv",delimiter=",",skiprows=1,dtype=int)[:,1:]
    return None
def shape(n):
    if n=="locus": f=np.load(O+"/slimorder/locus-faces.npy").astype(float); return f[np.isfinite(f).all((1,2))].reshape(-1,3)         # one piece, mean of the eight copies
    if n=="stem": return np.load(O+"/stemball/avg.npy").reshape(-1,3)                                        # one round, mean of the rounds turned back
    if n=="breadth": P=np.concatenate([rd(f"series/breadth-{i}") for i in(0,1)]); P=P[int(len(P)*.164):]; return P[P.max(1)>6]    # without the first 16.4%, whose hues are another picture's
    if n=="diagonal": return rd("one-offs/diagonal")
    if n=="fend": return np.load("analysis/ramps/work/fend.npy")[29404:]*[1,-1,1]+[0,255,0]
    if n=="dual-points": sys.path.insert(0,"analysis/dual-solid"); a=sys.argv; sys.argv=[a[0],O+"/dualfaces"]; from work import tris; sys.argv=a; return tris(O+"/dualfaces").reshape(-1,3)
    V,F=mesh(n); return on(V,F,200000,np.random.default_rng(0))
def tri(F): return np.concatenate([F[:,[0,k,k+1]] for k in range(1,F.shape[1]-1)])
def on(V,F,n,rng):
    "n points spread evenly over the faces"
    T=V[tri(np.asarray(F))]; a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); q=T[rng.choice(len(T),n,p=a/a.sum())]; u,v=np.sort(rng.random((2,n)),0); return q[:,0]*u[:,None]+q[:,1]*(v-u)[:,None]+q[:,2]*(1-v)[:,None]
