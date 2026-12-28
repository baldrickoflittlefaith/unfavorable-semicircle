"""Z1: are DUAL's groups pairs of triangles (1 2 3, 3 4 1) with a start that slips?  PYTHON -B pairs.py WORK"""
import sys, os, numpy as np; from place import groups; W=sys.argv[1]; np.set_printoptions(precision=3,suppress=True,linewidth=200)
def J(T,p,t=.6): a,b=T[:-1],T[1:]; return np.all([np.linalg.norm(a[:,i-1]-b[:,j-1],axis=1)<t for i,j in p],0).astype(float)
def ac(x): y=x-x.mean(); return np.array([(y[n:]*y[:len(y)-n]).mean() for n in range(1,13)])/y.var()
for n,T in (("DUAL",groups(W,"dual")),("FEND",groups(W,"fend")),("our Remesh control, depth 8",np.load(W+"/dual-ctl8.npy"))):
    print(n,"groups",len(T),"; error of a correlation about %.4f"%(len(T)**-.5))
    big=np.linalg.norm(T-np.roll(T,1,1),axis=2).min(1)>1.2
    for nm,p in (("3=1' and 1=3'",((3,1),(1,3))),("1=1' and 3=3'",((1,1),(3,3))),("3=1' only",((3,1),)),("1=3' only",((1,3),)),("1=1' only",((1,1),)),("2=2' only",((2,2),))):
        x=J(T,p); b=big[:-1]&big[1:]; print("  %-16s share %.3f (groups with all sides over 1.2: %.3f)  correlation at lag 1..12"%(nm,x.mean(),x[b].mean()),ac(x))
