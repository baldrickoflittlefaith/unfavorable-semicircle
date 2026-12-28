"""DELOCK's control again, with the known silent periods taken out.  python -B redelock.py WORK   then all_search.py on it, see run.sh"""
import sys; from across import *; from scipy.signal import resample_poly
W=sys.argv[1]+"/"; q=load(W+"sp-DELOCK.ogg")[:,0]; dead=np.load(W+"level.npy")<.026; K=int(len(q)/P)-1; k=np.array([i for i in range(K) if not dead[i+K0]]); r=np.concatenate([q[int(np.ceil(E0+i*P)):int(np.floor(S0+(i+1)*P))+1] for i in k]); y=resample_poly(r.astype("f8"),80,441); O=W+"own/"
y.astype("f2").tofile(O+"w/resDELOCK.f16"); print("restored %.1f s"%(len(r)/SR))
for n,c in (("list.tsv",1),("ch.tsv",1)):
    L=[l.split("\t") for l in open(O+n).read().splitlines()]
    for l in L:
        if l[0]=="resDELOCK": l[1]="%.3f"%(len(y)/8000)
    open(O+n,"w").write("\n".join("\t".join(l) for l in L)+"\n")
