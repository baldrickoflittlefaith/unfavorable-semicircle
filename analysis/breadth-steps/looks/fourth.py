import numpy as np,sys
BS=sys.argv[1]+"/bs"; sys.path.insert(0,BS); from seq import *
h=load(BS); P_=np.load(BS+"/present.npz"); st=P_["st"]; there=P_["there"]; ok=np.load(BS+"/start.npz")["ok"]; pos=np.cumsum(ok)-1; n=354; N=256*n; co=coef(N+10); r2=rnd(start(2,h),co)[:N]; keep=r2>=.5; m=np.cumsum(keep)-1; r4=rnd(start(4,h),co)
j,k,c=np.nonzero(st[...,0]); I=(j*16+k)*n+pos[c]; x=st[j,k,c,0]; j2,k2,c2=np.nonzero(st[...,1]); I2=(j2*16+k2)*n+177+pos[c2]; x2=st[j2,k2,c2,1]
for nm,I_,x_ in(("near",I,x),("far",I2,x2)):
    g=keep[I_]; q=r4[m[I_[g]]]; [print(nm,"sphere",s,np.histogram(q[x_[g]==s],bins=np.linspace(0,1,21))[0].tolist()) for s in(1,2)]
# predicted edges between kept corners, by class; share there
z=np.load(BS+"/old_cube.npz"); e=z["2.74e"]; ok2=ok; sz=np.zeros(N,int); sz[keep]=1+(r4[m[keep]]<.5)
B0,C0=18464,18464+98816; D0=C0+768*15; E0=D0+16*386*15; q=np.arange
def test(nm,s,a,b,cp):
    A=(a[0]*16+a[1])*n+pos[a[2]]+177*cp; B=(b[0]*16+b[1])*n+pos[b[2]]+177*cp; g=keep[A]&keep[B]; t=there[s,cp]; print(nm,"copy",cp+1,"possible",len(s),"both kept",g.sum(),"there of these",round(t[g].mean(),3),"there of others",round(t[~g].mean(),4),"by scaled ends 0,1,2:",[(int((g&((sz[A]==2).astype(int)+(sz[B]==2)==v)).sum()),round(t[g&((sz[A]==2).astype(int)+(sz[B]==2)==v)].mean(),3)) for v in(0,1,2)]); return g,t,A,B
cs=np.flatnonzero(ok); iso=np.array([15,36,80,93,116,141,148,150,155,158,180,199,200,304,309,374,381])
for cp,cc in((0,cs),(0,iso),(1,iso)):
    kk,ci,jj=[x.ravel() for x in np.meshgrid(q(16),cc,q(1,16),indexing="ij")]; test("Z",D0+(kk*386+ci)*15+jj-1,(jj,kk,ci),(jj,(kk+1)%16,ci),cp)
    jj,kk,ci=[x.ravel() for x in np.meshgrid(q(8,15),q(16),cc,indexing="ij")]; test("Y",B0+jj*6176+kk*386+ci,(jj,kk,ci),(jj+1,kk,ci),cp)
w=np.flatnonzero(ok[e[:,0]]&ok[e[:,1]]); ei,kk,jj=[x.ravel() for x in np.meshgrid(w,q(1,16),q(1,16),indexing="ij")]; test("own",E0+(ei*15+kk-1)*15+jj-1,(jj,kk,e[ei,0]),(jj,kk,e[ei,1]),0)
# total predicted number of edges for a full Solidify mesh
print("kept corners",keep.sum())
