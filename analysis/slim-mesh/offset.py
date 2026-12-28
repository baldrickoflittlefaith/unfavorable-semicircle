import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
F=np.load(o+"/flat.npy"); cl=np.load(o+"/cl.npy"); X=rounds(F); K=rounds(cl[:,None])[:,:,0]; p=np.load(o+"/pairs2.npy"); p=p[p[:,2]>12]; a,b=p[:,0].astype(int),p[:,1].astype(int)
# clean estimate of each place and round from its clean partners
D=[];who=[]
for k in range(6):
    for x,y in ((a,b),(b,a)):
        m=(K[k,x]==0)&(K[k,y]==1); d=X[k,y[m]]-X[k,x[m]]; D.append(d); who.append(np.c_[np.full(m.sum(),k),y[m],x[m]])
D=np.concatenate(D); who=np.concatenate(who); n=np.linalg.norm(D,axis=1); g=n<24; print(len(D),"disturbed minus clean, same corner; length per 2 levels",np.histogram(n,np.arange(0,40,2))[0].tolist())
for nm,M in (("RGB",np.eye(3)),("YUV",np.linalg.inv(np.array([[1.164,0,1.596],[1.164,-.392,-.813],[1.164,2.017,0]])).T)):
    d=D[g]@M; print(nm,"mean",d.mean(0).round(1)); 
    for c in range(3): print("  ",nm[c],np.histogram(d[:,c],np.arange(-20,21,1))[0].tolist())
    print("   corr",np.corrcoef(d.T).round(2).tolist())
np.savez(o+"/off.npz",D=D,who=who)
