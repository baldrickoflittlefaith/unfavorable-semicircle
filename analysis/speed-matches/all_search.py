"""Passes L and S.  SPEED=work python -B all_search.py CFG(mid|low|short) OUT.npz [longest target s] [longest slow one s] [test: comma list of slow IDs]
For every slow side x target side x direction (f direct, b backwards, u pitches upside down) x class of speed (0: 1.00, 1: 1.02 to 1.09, 2: more): the strongest line of up to 8 neighbours.
best[...]= strength, speed, start of the first piece in the slow one s, its place in the target s, pieces in line, start and end index, highest single score"""
from all_lib import *
cfg,out=sys.argv[1:3]; TL=float(sys.argv[3]) if len(sys.argv)>3 else 1e9; SL=float(sys.argv[4]) if len(sys.argv)>4 else 1e9; only=sys.argv[5].split(",") if len(sys.argv)>5 else None
rs,lk,win,ed,L,LM,B2,_,_=CFG[cfg]; MI=24 if cfg!="short" else 24; M=meta(); BL=[]; TR=[]; ST=[]; names=[]
dmax=lambda q,r:max(1,int(r/2*.9*q/ed[-1]))
for k,sec,ch,d,f in M:
    if sec<(15 if cfg!="short" else 2.2) or sec>TL: continue
    for c,x in channels(k,ch,d):
        x=torch.tensor(np.asarray(x),device=G); rt=RATE[k]; dd=dmax(1,rt); E=power(decimate(x,dd),rt/dd,1.,cfg)
        if E is None: continue
        F=feat(E,cfg)
        if F.abs().sum()==0: continue
        st=np.arange(0,max(1,len(F)-20),B2-L)
        for s in st: b=torch.zeros(B2,NB); q=F[s:s+B2].cpu(); b[:len(q)]=q; BL.append(b.half()); TR.append(len(names)); ST.append(s)
        names.append((k,c,len(F)))
TR=torch.tensor(TR,device=G); ST=torch.tensor(ST,device=G); nt=len(names); nb=len(BL); print("targets",nt,"blocks",nb,"rows",sum(n[2] for n in names),"%.0f s"%(time.time()-T0),flush=True)
FX=torch.empty(B2//2+1,NB,nb,dtype=torch.complex64,device=G); U=torch.empty(nb,B2,device=G)
for a in range(0,nb,256): b=torch.stack(BL[a:a+256]).to(G).float(); U[a:a+256]=b.square().sum(2); FX[:,:,a:a+256]=torch.fft.rfft(b,dim=1).permute(1,2,0)
del BL; c1=torch.nn.functional.pad(U.cumsum(1),(1,0)); c2=torch.nn.functional.pad(U.square().cumsum(1),(1,0)); del U; NRM={}
def norm(l):
    if l not in NRM:
        if len(NRM)>3: NRM.pop([k for k in NRM if k!=L][0])
        e=c1[:,l:]-c1[:,:-l]; p=e*e/(l*(c2[:,l:]-c2[:,:-l])).clamp(min=1e-6); NRM[l]=(p>=.25)/e.clamp(min=.3*l*NB*.5).sqrt()*float(np.sqrt(l/L))
    return NRM[l]
norm(L); order=torch.arange(nb,device=G)
def search(A,l):
    """A: pieces x l x 40, unit length -> best score and place (row) in every target"""
    n=len(A); FA=torch.fft.rfft(A,B2,dim=1).conj().permute(1,0,2); Y=torch.bmm(FA,FX); N=norm(l); v=torch.empty(n,nb,device=G); j=torch.empty(n,nb,dtype=torch.long,device=G)
    for a in range(0,nb,768): r=torch.fft.irfft(Y[:,:,a:a+768].permute(1,2,0),B2,dim=2)[:,:,:B2-l+1]; r*=N[a:a+768]; v[:,a:a+768],j[:,a:a+768]=r.max(2)
    I=TR.expand(n,-1); V=torch.zeros(n,nt,device=G).scatter_reduce_(1,I,v,"amax"); p=torch.where(v>=V[:,TR],ST+j,-1); P=torch.full((n,nt),-1,device=G).scatter_reduce_(1,I,p,"amax"); return V,P
S=[]; best=[]; ntemp=0; tq=time.time(); D8=torch.arange(8,device=G)
for k,sec,ch,d,f in M:
    if sec>SL or "JALVINSACH" in f or (only and k not in only) or (not only and sec<(20 if cfg!="short" else 2.2)): continue
    for c,x0 in channels(k,ch,d):
        x=torch.tensor(np.asarray(x0),device=G); last=0; res=torch.zeros(3,3,nt,8,device=G); used=0
        if x.abs().max()<1e-5: continue
        for iq,q in enumerate(QS):
            if sec/q<LM/rs+win: break
            rt=RATE[k]; dd=dmax(q,rt)
            if dd!=last: y=decimate(x,dd); last=dd
            E=power(y,rt/dd,float(q),cfg)
            if E is None: continue
            F=feat(E,cfg); n=len(F)//L; rest=len(F)-n*L; P=[(F[:n*L].reshape(n,L,NB),L)] if n else []
            if rest>=LM: P.append((F[n*L:n*L+rest][None],rest))
            if not P: continue
            sc=[]; pl=[]
            for A,l in P:
                u=A.square().sum(2); ok=(u.sum(1)**2/(u.square().sum(1)*l).clamp(min=1e-6)>=.25)&(u.sum(1)>.15*l*NB); A=A/A.square().sum((1,2),keepdim=True).clamp(min=1e-6).sqrt(); VV=[]; PP=[]
                g=torch.cat([A,A.flip(1),A.flip(2)]); idx=torch.nonzero(ok.repeat(3))[:,0]; V=torch.zeros(len(g),nt,device=G); Q=torch.zeros(len(g),nt,dtype=torch.long,device=G); used+=int(ok.sum())
                for a in range(0,len(idx),MI): i=idx[a:a+MI]; V[i],Q[i]=search(g[i],l)
                sc.append(V.reshape(3,-1,nt)); pl.append(Q.reshape(3,-1,nt)+(L-l)*torch.tensor([0,1,0],device=G)[:,None,None]*0)
            V=torch.cat(sc,1); Q=torch.cat(pl,1).float(); m=V.shape[1]; ls=torch.tensor([L]*n+([rest] if rest>=LM else []),device=G).float()
            # lines: direct r=place-i*L ; backwards r=place+length+i*L
            ii=torch.arange(m,device=G).float(); sg=torch.tensor([1.,-1.,1.],device=G)[:,None,None]; R=Q-sg*ii[None,:,None]*L; R[1]+=ls[:,None]
            V8=torch.nn.functional.pad(V,(0,0,0,7)).unfold(1,8,1); R8=torch.nn.functional.pad(R,(0,0,0,7),value=-1e9).unfold(1,8,1)   # 3 x m x nt x 8
            bestst=torch.zeros(3,nt,device=G); rec=torch.zeros(3,nt,8,device=G); tol0=(1.5 if cfg!="short" else .25)*rs
            for a in range(8):
                near=(R8-R8[...,a:a+1]).abs()<=tol0+.02*L*(D8-a).abs(); near&=V8>0; near&=V8[...,a:a+1]>0; s=(V8*near).sum(3); s,w=s.max(1); better=s>bestst
                nn=torch.gather(near.sum(3),1,w[:,None])[:,0]; r0=torch.gather(R8[...,a],1,w[:,None])[:,0]; mx=torch.gather(V8.amax(3),1,w[:,None])[:,0]; fi=torch.gather(near.float().argmax(3),1,w[:,None])[:,0]+w
                z=torch.stack([s,torch.full_like(s,float(q)),w*L/rs*float(q),r0/rs,nn.float(),fi.float(),(w+a).float(),mx],2); bestst=torch.where(better,s,bestst); rec=torch.where(better[...,None],z,rec)
            cl=0 if iq==0 else 1 if iq<5 else 2; b=rec[...,0]>res[:,cl,:,0]; res[:,cl]=torch.where(b[...,None],rec,res[:,cl])
        ntemp+=used; S.append((k,c,sec,used)); best.append(res.cpu().numpy()); print("%.0f"%(time.time()-T0),k,c,"%.0f"%sec,f.split("/")[-1][:30],used,flush=True)
        if len(S)%40==0: np.savez(out,best=np.stack(best),slow=np.array(S),targets=np.array(names))
np.savez(out,best=np.stack(best),slow=np.array(S),targets=np.array(names)); print("pieces",ntemp,"x 3 directions x",nt,"targets; %.0f s of search"%(time.time()-tq))
