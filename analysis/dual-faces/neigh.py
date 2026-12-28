"""Y4: corner order from the distances between neighbouring groups. PYTHON -B neigh.py WORK OLDWORK"""
import sys, itertools, os, numpy as np; from place import groups
W,O=sys.argv[1:3]; np.set_printoptions(precision=3,suppress=True,linewidth=200); TR=list(itertools.permutations(range(4),3)); nm=lambda t:"".join(str(i+1) for i in t)
def stat(T):
    o=[]
    for n in (1,2,3,4):
        a,b=T[:-n],T[n:]; ok=np.linalg.norm(a.mean(1)-b.mean(1),axis=1)<4; M=np.array([[((a[ok,i]-b[ok,j])**2).sum(1).mean() for j in range(3)] for i in range(3)])
        w=np.ones((3,3)); 
        if n==1: w[2,0]=0
        A=np.concatenate([np.kron(np.eye(3),np.ones((3,1))),np.kron(np.ones((3,1)),np.eye(3))],1); s=w.ravel()>0; r=np.zeros(9); r[s]=M.ravel()[s]-A[s]@np.linalg.lstsq(A[s],M.ravel()[s],rcond=None)[0]; o.append(r)
    return np.concatenate(o)
like=lambda a,b:float(a@b/np.sqrt((a@a)*(b@b)))
P={}
for nme,f,s in (("our solid","old-remesh-8-SMOOTH",100),("chart 3 sheet","sheet-8-SMOOTH",1)):
    z=np.load(f"{O}/{f}.npz"); Q=(z["V"]*s)[z["F"]][:280000].astype(float); P[nme]={t:stat(Q[:,list(t)]) for t in TR}
def tell(n,T):
    for k,p in P.items():
        for h,x in (("all",T),("first half",T[:len(T)//2]),("second half",T[len(T)//2:])):
            o=stat(x.astype(float)); L=sorted(((like(o,p[t]),nm(t)) for t in TR),reverse=True); print("%-22s against %-14s %-11s size %.4f |"%(n,k,h,np.sqrt((o**2).mean()))," ".join("%s %.2f"%(b,a) for a,b in L[:6]))
tell("FEND",groups(W,"fend")); tell("DUAL",groups(W,"dual"))
for D in (8,9):
    for k in ("true","ctl"):
        if os.path.exists(f"{W}/dual-{k}{D}.npy"): tell(f"control {k} depth {D}",np.load(f"{W}/dual-{k}{D}.npy"))
if os.path.exists(W+"/fend-ctl231.npy"): tell("FEND control 231",np.load(W+"/fend-ctl231.npy")); tell("FEND control 241",np.load(W+"/fend-ctl241.npy"))
