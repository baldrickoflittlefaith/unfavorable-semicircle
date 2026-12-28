"""U5: are the chains' lists the same in 2.79b and 4.2.23? PYTHON -B oldnew.py OLDWORK"""
import sys, numpy as np
for f in ("chains","unsub"):
    a,b=np.load(f"{sys.argv[1]}/old-{f}.npz"),np.load(f"{sys.argv[1]}/new-{f}.npz"); N=list(b["names"]); print(f)
    for i,n in enumerate(a["names"]):
        if n not in N or ("|" in n and "STL" not in n): continue
        j=N.index(n); S,T=a[f"T{i}"],b[f"T{j}"]; m=min(len(S),len(T)); print("  %-60s %7d %7d triangles; the same, place by place: %.4f of the shorter list"%(n,len(S),len(T),(S[:m]==T[:m]).all(1).mean()))
