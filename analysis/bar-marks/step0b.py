"""Step 0b: which marks follow which in BROTHER?   PY -B analysis/bar-marks/step0b.py WORK > analysis/bar-marks/step0b.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; W=sys.argv[1]
s=strip(np.load(f"{W}/brother.y.npy",mmap_mode="r")); i=full(s); c=cells(s[i]); cen=groups(c,K); np.save(W+"/cen.npy",cen); a=near(c,cen); o=np.argsort(cen.sum(1)); R=np.argsort(o); a=R[a]; cen=cen[o]
print("groups, levels upper left, upper right, lower left, lower right, share:"); n=np.bincount(a[:,1:9].ravel(),minlength=K)
for k in range(K): print(f"{k:2d}",cen[k].round().astype(int).tolist(),f"{n[k]/n.sum():.3f}")
x=a[:,1:8].ravel(); z=a[:,2:9].ravel(); h=np.bincount(x*K+z,minlength=K*K).reshape(K,K); e=np.outer(h.sum(1),h.sum(0))/h.sum(); print("times expected, x10 (rows: a mark, columns: the next)"); print("   "+" ".join(f"{k:3d}" for k in range(K)))
for k in range(K): print(f"{k:2d} "+" ".join(f"{10*v:3.0f}" if w>3 else "  ." for v,w in zip(h[k]/np.maximum(e[k],1e-9),e[k])))
