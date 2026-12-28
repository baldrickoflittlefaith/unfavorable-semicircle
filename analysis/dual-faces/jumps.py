"""Where do the jumps fall, and do groups pair up?  PYTHON -B jumps.py WORK"""
import sys, numpy as np; from decode import rgb
W=sys.argv[1]; np.set_printoptions(precision=3,suppress=True,linewidth=180)
for s,n,p in (("dual",10,6),("fend",20,3)):
    X=np.concatenate([rgb(np.load(f"{W}/{s}-{v}-webm.npy")) for v in range(n)]); print(s,len(X),"frames")
    L=np.cumsum([0]+[len(np.load(f"{W}/{s}-{v}-webm.npy",mmap_mode="r")) for v in range(n)])
    for v in range(n):
        d=np.linalg.norm(np.diff(X[L[v]:L[v+1]],axis=0),axis=1); i=np.arange(1,len(d)+1)
        print(v,"jumps over 6 by frame number mod %d:"%p,np.bincount(i[d>6]%p,minlength=p),"mod %d:"%(2*p),np.bincount(i[d>6]%(2*p),minlength=2*p),"mean squared step by place",np.array([(d[i%p==k]**2).mean() for k in range(p)]))
