import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
from collections import defaultdict
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); X=rounds(F); K=rounds(cl[:,None])[:,:,0]; p=np.load(o+"/pairs2.npy"); p=p[p[:,2]>11]
nb=defaultdict(list)
for x,y,s in p: nb[int(x)].append(int(y)); nb[int(y)].append(int(x))
R=[];meta=[]
for y in nb:
    v=np.array(nb[y])
    for k in range(6):
        if K[k,y]!=1: continue
        c=v[K[k,v]==0]
        if len(c)<2: continue
        z=X[k,c]; m=np.median(z,0)
        if np.abs(z-m).max()>4: continue
        R.append(X[k,y]-z.mean(0)); meta.append((k,y,*z.mean(0)))
R=np.array(R); meta=np.array(meta); print(len(R)); np.savez(o+"/off2.npz",R=R,meta=meta)
for c in range(3): print("RGB"[c],np.histogram(R[:,c],np.arange(-26,14))[0].tolist())
print("rows R offset, columns G offset, 2 levels, from -20 to 8"); print(np.histogram2d(R[:,0],R[:,1],np.arange(-20,10,2))[0].astype(int))
print("G rows B cols"); print(np.histogram2d(R[:,1],R[:,2],np.arange(-22,14,2))[0].astype(int))
