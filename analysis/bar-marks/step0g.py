"""Step 0g: does the number of certain marks set the width of the line?   PY -B analysis/bar-marks/step0g.py WORK > analysis/bar-marks/step0g.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import table; W=sys.argv[1]; T7,S7,sh=table(np.load(W+"/marks.npz"))
print("shapes:",T7.round().astype(int).tolist())
for n in("brother","belt"):
    s=strip(np.load(f"{W}/{n}.y.npy",mmap_mode="r")); i=full(s); f=s[i]; w=30-np.argmax((f[:,2:4]>60).any(1)[:,::-1],1); a,_,_=shapes(cells(f),T7,S7); C=np.stack([(a[:,:8]==k).sum(1) for k in range(7)],1); z=w==19; print(f"\n{n}: {z.sum()} of {len(z)} lines 19 wide ({z.mean():.3f})")
    for k in range(7): print(f"  shape {k}: share of 19 wide lines with 0, 1, 2, 3, 4 and more of it in places 0 to 7:",[f"{z[m].mean():.3f} of {m.sum()}" for m in [np.minimum(C[:,k],4)==j for j in range(5)]],"| by place:",[round(float(z[a[:,p]==k].mean()),3) for p in range(8)])
    X=np.c_[np.ones(len(z)),C[:,:]-C.mean(0)][:,:7]; b=np.zeros(7)
    for _ in range(30): p=1/(1+np.exp(-X@b)); H=(X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(7); b+=np.linalg.solve(H,X.T@(z-p))
    p=1/(1+np.exp(-X@b)); o=np.argsort(p); print("  log odds of 19 for one mark more of shape 0 to 5 in place of shape 6:",b[1:].round(2).tolist(),"; share of 19 wide in ten equal steps of the sum:",[round(float(z[q].mean()),3) for q in np.array_split(o,10)])
