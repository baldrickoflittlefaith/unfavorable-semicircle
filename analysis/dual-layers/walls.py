# ADDED AFTER face.py: its part a) can't tell walls from sheets (a sheet seen side-on is a long run too). Directions again, with bigger patches.
# usage: python walls.py > walls.txt
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree
P=np.array(Image.open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(float); U=np.unique(P[P.max(1)>6],axis=0)
V=U+np.random.default_rng(0).uniform(-.5,.5,U.shape); T=cKDTree(V); r=np.random.default_rng(1).choice(len(V),30000,replace=False)
print("a random smooth shape would give: facing 0.03, side-on 0.26, between 0.71")
for R in (7,9,12):
    n=[];
    for p,i in zip(V[r],T.query_ball_point(V[r],R)):
        if len(i)<25: continue
        q=V[i]-V[i].mean(0); w,e=np.linalg.eigh(q.T@q/len(i)); n.append((*np.abs(e[:,0]),w[0]/w[1]))
    n=np.array(n); g=n[:,3]<.25; print("patch %d levels: clear surface at %.2f of places"%(R,g.mean()))
    for a,c in enumerate("red green blue".split()): m=n[g,a]; f=(m>np.cos(np.radians(15))).mean(); s=(m<np.sin(np.radians(15))).mean(); print("   %-5s facing %.2f side-on %.2f between %.2f"%(c,f,s,1-f-s))
