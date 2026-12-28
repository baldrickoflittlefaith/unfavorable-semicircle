"""averages of STEM's parts, turned without a scale. -> S/parts.npz"""
import sys; sys.path.insert(0,'analysis/stem-blender'); from data import *
S=sys.argv[1]; A=rounds()
def rig(a,b):
    ca,cb=a.mean(0),b.mean(0); u,s,v=np.linalg.svd((b-cb).T@(a-ca)); r=u@v; return lambda x:(x-cb)@r+ca
def loc(a,n):
    X=[x[a:a+n] for x in A if np.isfinite(x[a:a+n]).all()]; m=np.mean([x.mean(1) for x in X],0)
    for _ in range(5): F=[rig(m,x.mean(1)) for x in X]; m=np.mean([f(x.mean(1)) for f,x in zip(F,X)],0)
    Y=np.array([f(x.reshape(-1,3)).reshape(-1,4,3) for f,x in zip(F,X)]); return Y
o={}
for nm,a,n in (('d0',7,2176),('lump',2183,9042),('d1',11225,2176),('d2',13401,2176),('d3',15577,1446),('d4',17023,2176),('d5',19199,2176),('d6',21375,2176),('d7',23551,2176),('half',25727,3328),('big',29055,160),('rest',29215,49032-29215)):
    Y=loc(a,n); o[nm]=Y; m=Y.mean(2); k=len(Y); s=np.sqrt(m.var(0,ddof=1).mean()); print(nm,Y.shape,'spread',m.mean(0).std(0).round(2),'noise of a middle per direction, average of rounds',round(s/np.sqrt(k),3),'centre',m.mean((0,1)).round(2),'corner off middle rms',np.sqrt(((Y-Y.mean(2,keepdims=True)).mean(0)**2).sum(-1).mean()).round(3))
np.savez(S+'/parts.npz',**o)
