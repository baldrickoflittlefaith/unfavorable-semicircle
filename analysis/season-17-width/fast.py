"""fast.py : the consensus step of straighten2/consensus.py on the graphics card, several trial values side by side. Same rules, same double-precision sums, same ties: the result must be the same to the last video (compare.py). The frozen files are not changed."""
import consensus as K, numpy as np, torch
D='cuda'; old_consensus=K.consensus
@torch.no_grad()
def paths(A,lo,hi,W,KM,ems):
    """path() for several em at once. A: n,W+2; ems: B,n (float32)"""
    n=len(A); B=len(ems); G=int((hi-lo).max())+1; At=torch.as_tensor(A,device=D).double(); e=torch.as_tensor(np.asarray(ems,np.float32),device=D).double(); ad=A.shape[1]
    H=torch.full((B,G,W),-1,dtype=torch.int32,device=D); c=torch.full((B,G),-1e18,dtype=torch.float64,device=D); bk=torch.zeros((n,B,G),dtype=torch.uint8,device=D); st=torch.arange(G,device=D); kk=torch.arange(1,KM+1,device=D); wt=torch.arange(1,KM+2,device=D,dtype=torch.uint8); shm=int(max(0,np.diff(lo).max())) if n>1 else 0; low=min(0,int(np.diff(lo).min())) if n>1 else 0
    buf=torch.full((B,KM-low+G+shm),-1e18,dtype=torch.float64,device=D); z=KM-low; m1=torch.tensor(-1,dtype=torch.int32,device=D)
    for i in range(n):
        top=min(G,int(hi[i]-lo[i])+1); l=int(lo[i])
        if i==0: nc=torch.full((B,G),-1e18,dtype=torch.float64,device=D); nc[:,0]=0.; b=torch.zeros((B,G),dtype=torch.int64,device=D)
        else:
            sh=l-int(lo[i-1]); buf[:,z:z+G]=c; w=buf[:,z+sh-KM:z+sh+G].unfold(1,KM+1,1); nc=w.amax(2); b=KM+1-((w==nc[...,None])*wt).amax(2).long()      # equal sums: the fewest empty places, as in path()
            nc[:,top:]=-1e18; b[:,top:]=0; H=H.gather(1,(st+sh-b).clamp(0,G-1)[...,None].expand(-1,-1,W))
        bk[i]=b.to(torch.uint8); p=st+(i+l); cl=((p[:,None]-kk)%W)[None].expand(B,-1,-1); H.scatter_(2,cl,torch.where(kk<=b[...,None],m1,H.gather(2,cl))); pc=(p%W)[None,:,None].expand(B,-1,-1); a=H.gather(2,pc)[...,0].long(); d=i-a; ok=(a>=0)&(d<ad)
        nc=nc+torch.where(ok,At[i][d.clamp(0,ad-1)],torch.where((a<0)&(p>=W),e[:,i:i+1],0.))*(nc>=-1e17); H.scatter_(2,pc,i); c=nc
    s=c.cpu().numpy(); out=[]; bn=bk.cpu().numpy()
    for q in range(B):
        t=int(np.argmax(s[q])); assert s[q,t]>-1e17; o=np.zeros(n,np.int64)
        for i in range(n-1,-1,-1):
            o[i]=i+lo[i]+t
            if i: t=t+(lo[i]-lo[i-1])-int(bn[i,q,t])
        out.append(o-o[0])
    return out
def consensus(S,W,tol=1,lam=0.,room=15,KM=40,rule=3):
    if rule!=3 or lam or W<=KM: return old_consensus(S,W,tol,lam,room,KM,rule)
    S=np.asarray(S,np.int64); S=S-S[:,:1]; n=S.shape[1]; A=K.shares(S,W,tol); g=S-np.arange(n); lo=np.maximum.accumulate(np.maximum(g.min(0)-room,0)); lo=np.minimum.accumulate(lo[::-1])[::-1]; hi=g.max(0)+room; lo[0]=0
    for i in range(n-2,-1,-1): lo[i]=max(lo[i],0) if i==0 else max(lo[i],lo[i+1]-KM//2) if lo[i+1]-lo[i]>KM//2 else lo[i]
    hi=np.maximum(hi,lo+1); lo[0]=0; assert (np.diff(lo)<=KM//2)[1:].all(); lo,hi=lo.astype(np.int64),np.maximum(hi,lo+1).astype(np.int64); em=K.empties(S,W); want=em.sum(); known={}
    def tree(u,v,k): m=(u+v)/2; return [m]+(tree(u,m,k-1)+tree(m,v,k-1) if k>1 else [])
    def run(m,ahead):
        if m not in known:
            for _ in range(200):
                try: r=paths(A,lo,hi,W,KM,[em if q is None else em+q for q in ahead]); break
                except torch.OutOfMemoryError: torch.cuda.empty_cache(); ahead=[m]
            known.update(zip(ahead,r))
        return known[m]
    u,v=0.,1.; p=run(None,[None]+tree(u,v,2))
    for j in range(7):
        m=(u+v)/2; p=run(m,tree(u,v,min(3,7-j))); at=np.zeros(p[-1]+1,bool); at[p]=1; have=(~at[p[p>=W]-W]).sum()
        if abs(have-want)<=.03*want: break
        u,v=(m,v) if have<want else (u,m)
    return p,A
def install(): import method; K.consensus=consensus; method.consensus=consensus
