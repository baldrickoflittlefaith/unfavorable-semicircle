import numpy as np,sys
BS=sys.argv[1]+"/bs"; sys.path.insert(0,BS); from seq import *
h=load(BS); st=np.load(BS+"/present.npz")["st"]; ok=np.load(BS+"/start.npz")["ok"]; co=coef(256*425+500); iso=[15,36,80,93,116,141,148,150,155,158,180,199,200,304,309,374,381]
R=[rnd(start(s,h),co) for s in range(0,201)]
for with113 in (1,0):
    o=ok.copy(); o[113]=bool(with113); pos=np.cumsum(o)-1; j,k,c=np.nonzero(st[:,:,:,0]); x=st[j,k,c,0]; j2,k2,c2=np.nonzero(st[:,:,:,1]); x2=st[j2,k2,c2,1]; res=[]
    for n in range(170,421):
        I=(j*16+k)*n+pos[c]
        for s,r in enumerate(R):
            q=r[I]; z=(q.mean()-.5)*np.sqrt(12*len(q)); a=q[x==1]; b=q[x==2]; w=(a.mean()-b.mean())/np.sqrt(1/12/len(a)+1/12/len(b)); res.append((abs(z),"seen",n,s,z)); res.append((abs(w),"radius",n,s,w))
    res.sort(reverse=True); print("113 in" if with113 else "113 out"); [print("  ",x) for x in res[:6]]
