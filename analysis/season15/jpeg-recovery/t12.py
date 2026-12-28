# every combination of step directions for the regions in the last rows. usage: t10.py clip firstrow
from joint3 import *
import sys,itertools,time
k=sys.argv[1];R0=int(sys.argv[2]);d=setup(k,c0=.17);r=np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int);E=d['E']
if k[0]=='c':r[127,84:]=r[126,84:]
r=np.roll(r.ravel(),int(sys.argv[4]) if len(sys.argv)>4 else 0).reshape(128,128);rr0=r.copy();rr0[:R0]=r[R0];lab,sz=regions(rr0);low=lab[R0:];ids=sorted(set(low.ravel().tolist()));nb={i:set() for i in ids}
for x,y in((low[:,1:],low[:,:-1]),(low[1:],low[:-1])):
    for a,b in set(zip(x[x!=y].tolist(),y[x!=y].tolist())):nb[a].add(b);nb[b].add(a)
par={};order=[low[-1,-1]];seen={order[0]}
for a in order:
    for b in sorted(nb[a]):
        if b not in seen:seen.add(b);par[b]=a;order.append(b)
w=d['w'].copy();w[:E-int((128-R0)*48.2)]=0;dd=dict(d,w=w,wr=d['wr']*0);n=len(order)-1;print(k,'regions',n+1,'combinations',2**n*8,'nothing %.0f'%(d['y']**2*w).sum(),flush=True)
t=time.time();S=[];ph0=PH*0
for c in itertools.product((-1,1),repeat=n):
    lev={order[0]:int(low[-1,-1]) and 1}
    for b,s in zip(order[1:],c):lev[b]=lev[par[b]]+s
    L=np.zeros((128,128),int)
    for a,v in lev.items():L[lab==a]=v
    for p in range(8):S.append((anneal(dd,L,p,0,1,.1,ph=ph0)[0],p,c))
    if time.time()-t>100:print('stopped early');break
S.sort(key=lambda t:t[0]);print('%.0fs'%(time.time()-t),'tried',len(S),'best fixed-edge',[round(q[0]) for q in S[:4]],flush=True)
seen_=set();S=[q for q in S if not(q[2] in seen_ or seen_.add(q[2]))];wr=d['wr'].copy();wr[:R0*48]=0;dd=dict(d,w=w,wr=wr);R=[];t=time.time();lim=float(sys.argv[3])
for a,p,c in S:
    lev={order[0]:int(low[-1,-1])}
    for b,q in zip(order[1:],c):lev[b]=lev[par[b]]+q
    L=np.zeros((128,128),int)
    for g,v in lev.items():L[lab==g]=v
    L=np.stack([L,0*L,0*L]);e,L2,pad,out,_,_=anneal(dd,L,p,25000,4,.4,len(R),boxr=(R0,128,0,128));R.append((e,pad,out[:3].round().tolist(),L2[0],c))
    if len(R)%200==0:R.sort(key=lambda t:t[0]);print(len(R),'%.0fs'%(time.time()-t),[(round(q[0]),q[1],q[2][0]) for q in R[:4]],flush=True)
    if time.time()-t>lim:break
R.sort(key=lambda t:t[0]);print('fitted',len(R));b=R[0][3]
for q in R[:10]:print('%.0f'%q[0],q[1],q[2],'same as best %.3f'%(q[3][R0:]-q[3][127,0]==b[R0:]-b[127,0]).mean(),q[4])
np.savez('t10_%s_%d.npz'%(k,R0),L=np.stack([q[3] for q in R[:10]]),pad=[q[1] for q in R[:10]],e=[q[0] for q in R[:10]])
