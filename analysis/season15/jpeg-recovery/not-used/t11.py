# a band of rows with few regions: every step direction and every offset, then a local fit of the best. The offset is not assumed.
# usage: t11.py clip height seconds [roll: control, refinement map moved by that many blocks]
from joint3 import *
import sys,itertools,time
k=sys.argv[1];H=int(sys.argv[2]);lim=float(sys.argv[3]);roll=int(sys.argv[4]) if len(sys.argv)>4 else 0
d=setup(k,c0=.17);r=np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int);r=np.roll(r.ravel(),roll).reshape(128,128);E=d['E'];c=[]
for R in range(6,128-H+1):
    lab,sz=regions(np.vstack([r[R:R+H],np.tile(2+np.arange(128)%2,(128-H,1))])) if 0 else (None,None)
    s=np.array([(r[i,1:]!=r[i,:-1]).sum() for i in range(R,R+H)]).sum();c.append((s,R))
c.sort();use=[]
for s,R in c:
    if s>0 and all(abs(R-q)>=H for q in use):use.append(R)
t00=time.time()
for R0 in use:
    if time.time()-t00>lim:break
    rr0=r.copy();rr0[:R0]=r[R0];rr0[R0+H:]=r[R0+H-1];lab,sz=regions(rr0);low=lab[R0:R0+H];ids=sorted(set(low.ravel().tolist()))
    if len(ids)>8 or len(ids)<3:continue
    nb={i:set() for i in ids}
    for x,y in((low[:,1:],low[:,:-1]),(low[1:],low[:-1])):
        for a,b in set(zip(x[x!=y].tolist(),y[x!=y].tolist())):nb[a].add(b);nb[b].add(a)
    par={};order=[low[-1,-1]];seen={order[0]}
    for a in order:
        for b in sorted(nb[a]):
            if b not in seen:seen.add(b);par[b]=a;order.append(b)
    M=127-(R0+H-1);nc=2*(r[R0+H:,1:]!=r[R0+H:,:-1]).sum();S=[];w0=d['w']
    for q in itertools.product((-1,1),repeat=len(order)-1):
        lev={order[0]:int(low[-1,-1])}
        for b,s in zip(order[1:],q):lev[b]=lev[par[b]]+s
        L=np.zeros((128,128),int)
        for g,v in lev.items():L[lab==g]=v
        L[R0+H:]=L[R0+H-1,127];L[:R0]=L[R0,0]
        for off in range(0,int(nc)+60):
            # keep only the band's bytes
            e=E*8-off-384*M;a=e-H*384-60
            if a<0:break
            S.append((off,q,L)) if 0 else None
            w=np.zeros(E);w[max(0,a//8):e//8]=w0[max(0,a//8):e//8];n0=(d['y']**2*w).sum();x=anneal(dict(d,w=w,wr=d['wr']*0),L,off,0,1,.1,ph=PH*0)[0];S.append((x-n0,off,q,n0))
        if time.time()-t00>lim+60:break
    S.sort(key=lambda t:t[0]);sc=np.array([s[0] for s in S]);out=[]
    for x,off,q,n0 in S[:40]:
        lev={order[0]:int(low[-1,-1])}
        for b,s in zip(order[1:],q):lev[b]=lev[par[b]]+s
        L=np.zeros((128,128),int)
        for g,v in lev.items():L[lab==g]=v
        L[R0+H:]=L[R0+H-1,127];L[:R0]=L[R0,0];e=E*8-off-384*M;a=e-H*384-60;w=np.zeros(E);w[max(0,a//8):e//8]=w0[max(0,a//8):e//8];wr=np.zeros(6144);wr[R0*48:(R0+H)*48]=d['wr'][R0*48:(R0+H)*48]
        z=anneal(dict(d,w=w,wr=wr),L,off,30000,3,.3,1,boxr=(R0,R0+H,0,128),anchor=0);out.append((z[3][0]-n0,off,z[2],q))
    out.sort(key=lambda t:t[0]);print(k,'rows',R0,R0+H-1,'regions',len(ids),'offsets',int(nc)+60,'fixed edges best',[(round(s[0]),s[1]) for s in S[:4]],'median %.0f'%np.median(sc),'| fitted gain',[(round(o[0]),o[1],o[2]) for o in out[:5]],'nothing %.0f'%S[0][3],flush=True)
