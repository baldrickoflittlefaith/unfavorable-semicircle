"""Test 6d: the score of test 5 for large spheres only (hollow of radius 6 boxes or more).   usage: eye3.py"""
import sys; sys.path.insert(0,"analysis/slim-model"); from eye import *
def big(I):
    G=box(I); best=(-1,)
    for c in np.stack(np.meshgrid(*[np.arange(1,s-1.5,1.) for s in G.shape],indexing="ij"),-1).reshape(-1,3):
        o,w=profile(G,c,U); up=np.maximum.accumulate(o[::-1])[::-1]; dn=np.maximum.accumulate(np.where(np.arange(NRAD)>=12,o,0)); r=np.arange(24,NRAD-4); s=np.minimum(np.minimum(up[r+4]/.5,w[r]/.4),dn[r-4]/.35); k=int(np.argmax(s))
        if s[k]>best[0]: best=(float(s[k]),up[r[k]+4].round(2),w[r[k]].round(2),dn[r[k]-4].round(2),r[k]*ST,(c+I.min(0)-2).tolist())
    return best
g=np.stack(np.meshgrid(*[np.arange(-14,15)]*3,indexing="ij"),-1).reshape(-1,3); q=g+np.array([.3,.2,.1]); R=np.linalg.norm(q,axis=1); st=(np.hypot(q[:,0],q[:,1])<1.6)&(q[:,2]<0)
print("score, A, B, C, radius of the hollow, centre"); print("PLANTED BY US, spheres 12 and 9, half ball 5, stalk:",big(g[((R<12)&(R>9))|((R<5)&(q[:,0]>0))|(st&(R<12))])); print("PLANTED BY US, spheres 9 and 7, half ball 4, stalk:",big(g[((R<9)&(R>7))|((R<4)&(q[:,0]>0))|(st&(R<9))])); print("SLIM:",big(slim()))
v=np.array([big(porous(k))[0] for k in range(20)]); print("20 lumps with holes (PLANTED BY US): median %.2f, best %.2f"%(np.median(v),v.max()))
