"""Test 20.  PYTHON -B analysis/slim-mesh/fill.py SCRATCH"""
import sys,pickle; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from collections import defaultdict
from contour import walk
P=14130; T=(np.arange(2,2+P)%P).reshape(-1,3); nt=len(T); S=np.load(o+"/S.npy").astype("f4"); z=np.load(o+"/contour.npz"); rank=walk(6); inv=np.zeros((rank.max()+1,4),int); w=np.argwhere(rank>=0); inv[rank[rank>=0]]=w
E=np.eye(3,dtype=int)
# coordinates now in the walk's own frame (all axes reversed against grid.py): C = A - e(a), B = A -+ e(a-1), a = d+2 mod 3
def corners(r,s):
    q=inv[r,:3]; a=(inv[r,3]+2)%3; b=(a-1)%3; hi=q+E[a]+E[b]
    return (hi,hi-E[b],hi-E[a]) if s==1 else (hi-E[b],hi,q)
at,cell,orient,tri,L,lab=pickle.load(open(o+"/join.pkl","rb")); i=max(at,key=lambda i:len(at[i])); pos=at[i]; mx=z["mx"]; sh=z["best"]
place=np.full((nt,2),-1); occ=defaultdict(list)
f=lambda g:tuple((mx-np.array(pos[g])+sh+0).tolist())
for t,r in zip(z["t"],z["r"]):
    A,B,C=(np.array(f(g)) for g in L[t]); ok=[s for s in (1,-1) if all((x==y).all() for x,y in zip(corners(r,s),(A,B,C)))]; assert len(ok)==1,(t,A,B,C,corners(r,1)); place[t]=(r,ok[0])
for t in np.where(place[:,0]>=0)[0]:
    for x,c in zip(T[t],corners(*place[t])): occ[tuple(c.tolist())].append(x)
print("from the patch",(place[:,0]>=0).sum())
live=set(); cache=[-1,None]   # squares that touch an occupied cell
def wake(c):
    for d in range(3):
        for u in (0,1):
            for v in (0,1):
                q=np.array(c)-E[(d+1)%3]*u-E[(d+2)%3]*v
                if (q>=0).all() and (q<64).all() and rank[q[0],q[1],q[2],d]>=0: live.add(int(rank[q[0],q[1],q[2],d]))
for c in list(occ): wake(c)
def options(t,lim=6000):
    k=np.where(place[:,0]>=0)[0]; k=k[k!=t]; a=k[k<t]; b=k[k>t]; lo=place[a[-1],0]+1 if len(a) else 0; hi=place[b[0],0] if len(b) else len(inv)
    out=[]; near=np.array(sorted(live)) if len(live)!=cache[0] else cache[1]; cache[0],cache[1]=len(live),near
    for r in near[np.searchsorted(near,lo):np.searchsorted(near,hi)]:
        q=inv[r,:3]; c=[tuple((q+E[(inv[r,3]+1)%3]*u+E[(inv[r,3]+2)%3]*v).tolist()) for u in (0,1) for v in (0,1)]
        if sum(x in occ for x in c)==0: continue
        for s in (1,-1):
            e=0;n=0
            for x,cc in zip(T[t],corners(r,s)):
                m=[y for y in occ.get(tuple(cc.tolist()),()) if y!=x and y not in T[t]]
                if m: e+=float(np.clip(S[x,m].mean(),-25,25)); n+=1
            out.append((e,n,r,s))
    out.sort(reverse=True); return out,(lo,hi)
def put(t,r,s):
    place[t]=(r,s)
    for x,c in zip(T[t],corners(r,s)): occ[tuple(c.tolist())].append(x); wake(c.tolist())
def take(t):
    for x,c in zip(T[t],corners(*place[t])): occ[tuple(c.tolist())].remove(x); 
    for c in corners(*place[t]):
        k=tuple(c.tolist())
        if not occ[k]: del occ[k]
    r=place[t].copy(); place[t]=-1; return r
for lead,need in ((20,30),(15,20),(10,15),(8,12),(6,8)):
    while True:
        n=0
        for t in np.where(place[:,0]<0)[0]:
            op,_=options(t)
            if op and op[0][0]>=need and op[0][0]-(op[1][0] if len(op)>1 else 0)>=lead: put(t,op[0][2],op[0][3]); n+=1
        print("lead",lead,"sum",need,"added",n,"placed",(place[:,0]>=0).sum(),"cells",len(occ),flush=True)
        if n<3: break
np.save(o+"/place.npy",place); pickle.dump(dict(occ),open(o+"/occ.pkl","wb"))
rng=np.random.default_rng(5); good=0; far=[]; 
for t in rng.choice(np.where(place[:,0]>=0)[0],300,replace=False):
    r=take(t); op,_=options(t); hit=bool(op) and (op[0][2],op[0][3])==tuple(r); good+=hit; put(t,*r)
print("held out: back to the same square",good,"of 300")
same=[S[a,b] for v in occ.values() for i,a in enumerate(v) for b in v[:i]]; nb=[S[a,b] for c,v in occ.items() for d in range(3) for a in v for b in occ.get(tuple((np.array(c)+E[d]).tolist()),())]
print("places in one cell:",len(same),"over 0:",np.mean(np.array(same)>0).round(4),"over 8:",np.mean(np.array(same)>8).round(3),"| neighbouring cells over 0:",np.mean(np.array(nb)>0).round(4)); k=np.where(place[:,0]>=0)[0]; print("order: out of order",(np.diff(place[k,0])<=0).sum(),"| squares used twice",len(k)-len(set(place[k,0].tolist())))
print("not placed:",np.where(place[:,0]<0)[0].tolist()[:60])
