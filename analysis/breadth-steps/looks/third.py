import numpy as np,sys
BS=sys.argv[1]+"/bs"; sys.path.insert(0,BS); from seq import *
h=load(BS); st=np.load(BS+"/present.npz")["st"]; ok=np.load(BS+"/start.npz")["ok"]; pos=np.cumsum(ok)-1; n=354; N=256*n; co=coef(N+10); r2=rnd(start(2,h),co)
j,k,c=np.nonzero(st[...,0]); I=(j*16+k)*n+pos[c]; x=st[j,k,c,0]; j2,k2,c2=np.nonzero(st[...,1]); I2=(j2*16+k2)*n+177+pos[c2]; x2=st[j2,k2,c2,1]
for nm,q in(("near",r2[I]),("far",r2[I2])): print(nm,np.histogram(q,bins=np.linspace(0,1,21))[0].tolist())
keep=r2[:N]>=.5; print("kept after seed 2",keep.sum()); m=np.cumsum(keep)-1
# next seeds on the compact mesh
g=keep[I]; g2=keep[I2]; A=m[I[g]]; B=m[I2[g2]]; xa=x[g]; xb=x2[g2]; res=[]
for s in range(0,60):
    r=rnd(start(s,h),co); qa,qb=r[A],r[B]; z=lambda q:(q.mean()-.5)*np.sqrt(12*len(q)); w=lambda q,y:(q[y==1].mean()-q[y==2].mean())/np.sqrt(1/12/(y==1).sum()+1/12/(y==2).sum()); res.append((s,round(z(qa),1),round(z(qb),1),round(w(qa,xa),1),round(w(qb,xb),1)))
print([t for t in res if max(map(abs,t[1:]))>4.5]); print(res[:6])
