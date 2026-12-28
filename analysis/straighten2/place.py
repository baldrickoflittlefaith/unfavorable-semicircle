"""Placing the videos with the picture model. Everything on the graphics card.
sweep(): many layouts side by side, row after row. For each, the exact probability of the next row over all ways of leaving places empty (forward sums), layouts kept in proportion to it, then one way drawn (backward).
The loss rate of each layout drifts from row to row and is chosen by the same probabilities. Its log evidence is an honest one: every colour is judged before it is used."""
import torch,numpy as np
from net import *
import numba as nb,os
D='cuda'; nb.set_num_threads(2)
@nb.njit(cache=False)
def lse(a,b):
    if a<b: a,b=b,a
    return a if b<a-40 else a+np.log1p(np.exp(b-a))
@nb.njit(cache=False)
def fwd(E,lm,lh,k0,left,T,free):
    """one row: A[p,j,k] = log probability of having used p places and j videos, k: class of the present gap. left: videos there are; free: places after the last video cost nothing"""
    J=E.shape[0]; A=np.full((T+1,J+1,4),-1e9,np.float32); A[0,0,k0]=0
    for p in range(T):
        for j in range(min(p,J,left)+1):
            a0,a1,a2,a3=A[p,j]
            if a0<-1e8 and a1<-1e8 and a2<-1e8 and a3<-1e8: continue
            f=free and j==left
            z0=a0 if f else a0+lm[0]; z1=a1 if f else a1+lm[1]; z2=a2 if f else a2+lm[2]; z3=a3 if f else a3+lm[3]
            A[p+1,j,1]=z0; A[p+1,j,2]=z1; A[p+1,j,3]=lse(z2,z3)
            if j<left and j<J: 
                e=E[j,p]; A[p+1,j+1,0]=lse(lse(a0+lh[0]+e[0],a1+lh[1]+e[1]),lse(a2+lh[2]+e[2],a3+lh[3]+e[3]))
    return A
@nb.njit(cache=False)
def draw_(v,t,u):
    m=v[0]
    for x in v: m=max(m,x)
    c=0.; q=np.empty(len(v))
    for i in range(len(v)): q[i]=np.exp((v[i]-m)/t) if v[i]>-1e8 else 0.; c+=q[i]
    u*=c; b=0
    for i in range(len(v)):
        if q[i]>0: b=i; u-=q[i]
        if q[i]>0 and u<=0: return i
    return b
@nb.njit(cache=False)
def back(A,E,lm,lh,left,free,T,j,k,t,U):
    """one way drawn backwards from (T,j,k): place of each video"""
    o=np.full(j,-1,np.int64); v=np.empty(4); w=np.empty(2)
    for p in range(T-1,-1,-1):
        if k==0:
            j-=1; o[j]=p
            for c in range(4): v[c]=A[p,j,c]+lh[c]+E[j,p,c]
            k=draw_(v,t,U[p])
        elif k==1: k=0
        elif k==2: k=1
        else:
            f=free and j==left
            for c in range(2): w[c]=A[p,j,2+c]+(0. if f else lm[2+c])
            k=2+draw_(w,t,U[p])
    return o
@nb.njit(cache=False,parallel=True)
def ends(E,lm,lh,k0,left,T,free):
    P=len(E); o=np.empty((P,E.shape[1]+1,4),np.float32)
    for a in nb.prange(P): o[a]=fwd(E[a],lm[a],lh[a],k0[a],left[a],T[a],free)[T[a]]
    return o
@nb.njit(cache=False,parallel=True)
def ways(E,lm,lh,k0,left,T,free,s,j,k,t,U,out):
    for b in nb.prange(len(s)):
        a=s[b]; A=fwd(E[a],lm[a],lh[a],k0[a],left[a],T[a],free); o=back(A,E[a],lm[a],lh[a],left[a],free,T[a],j[b],k[b],t,U[b]); out[b,:len(o)]=o
def patient(f):
    """the card is shared: if its memory is taken, wait and begin the step again"""
    import time,functools
    @functools.wraps(f)
    def g(*a,**k):
        for t in range(200):
            try: return f(*a,**k)
            except torch.OutOfMemoryError: pass
            torch.cuda.empty_cache(); time.sleep(10)
        raise MemoryError('no room on the card')
    return g
def pick(l,g): return (l-torch.log(-torch.log(torch.rand(l.shape,device=D,generator=g).clamp(1e-12,1-1e-7)))).argmax(1)      # one draw a row, probabilities exp(l); never an impossible one
def getnet(f): return make(torch.load(f,weights_only=True)['ema']).to(D).eval()
def table(net,h,Y,V,i0,J,chunk=1<<19,lim=None):
    """E[P,j,p,k]: log probability of video i0+j at column p after a gap of class k. h: P,W,H. Y: n+pad,3 colours padded by 2 in front; V known"""
    P,W,Hh=h.shape; j=torch.arange(J,device=D); ix=(i0[:,None]+j[None]).clamp(max=len(Y)-3)+2             # place in padded list
    y,y1,y2,v,v1,v2=Y[ix],Y[ix-1],Y[ix-2],V[ix],V[ix-1],V[ix-2]; E=torch.zeros(P,J,W,KC,device=D)
    ok=(j[None,:,None]<=torch.arange(W,device=D)[None,None])&(v>0)[:,:,None]
    if lim is not None: ok=ok&lim
    I=ok.nonzero()
    with torch.autocast('cuda',dtype=torch.bfloat16):
        l=torch.stack([net.left(y1,v1,y2,v2,torch.full_like(ix,k)) for k in range(KC)],2)      # P,J,K,H
        for s in range(0,len(I),chunk//KC):
            a,b,c=I[s:s+chunk//KC].T; q=net.params(h[a,c][:,None],l[a,b]); E[a,b,c]=logp(q,y[a,b][:,None]).float()
    return E
def alone(net,Y,V,W):
    """log probability of each video from the two before it only, no rows: what a video is worth against, so that layouts which have placed more or fewer videos can be compared"""
    n=len(Y)-4; i=torch.arange(n,device=D)+2
    with torch.autocast('cuda',dtype=torch.bfloat16): h=net.ctx(torch.zeros(1,4,2*R,W+2*M,device=D))[0].mean(0,keepdim=True); q=net.params(h,net.left(Y[i-1],V[i-1],Y[i-2],V[i-2],torch.zeros_like(i))); return logp(q,Y[i]).float()*V[i]
def window(C,row,W):
    """context for the row `row` of every canvas C (P,N,4: colour -1..1 and held, all zero where nothing known). C has R+1 rows of padding in front. own row hidden"""
    pos=torch.arange(-M,W+M,device=D); rows=torch.tensor([k for k in range(-R,R+1) if k],device=D); r0=(row+R+1)*W; I=r0+rows[:,None]*W+pos[None]; X=C[:,I]; own=((I>=r0)&(I<r0+W)); X=X*(~own)[None,...,None]; return X.permute(0,3,1,2)
def prior(rate,burst=.036):
    """log chances of (missing, held) by gap class before the place"""
    m=torch.stack([rate]+[(rate+burst*(1-rate)).clamp(max=.95)]*(KC-1),-1); return torch.log(m),torch.log1p(-m)
@patient
@torch.no_grad()
def sweep(net,x,W,P=64,hid=None,seed=1,rate0=None,step=.35,G=None,verbose=False,fixed=None):
    """x: n,3 colours. returns positions of P layouts (P,n), evidence, rates by row"""
    g=torch.Generator(D).manual_seed(seed); n=len(x); x=torch.as_tensor(np.asarray(x).round(),dtype=torch.float32,device=D); v=torch.ones(n,device=D) if hid is None else 1-torch.as_tensor(hid,device=D).float()
    Y=torch.cat([torch.full((2,3),127.5,device=D),x,torch.zeros(2,3,device=D)]); V=torch.cat([torch.zeros(2,device=D),v,torch.zeros(2,device=D)]); Rw=int(n/W*8)+8; C=torch.zeros(P,(Rw+2*R+2)*W,4,device=D)
    i0=torch.zeros(P,dtype=torch.long,device=D); k0=torch.zeros(P,dtype=torch.long,device=D); pos=torch.zeros(P,n,dtype=torch.long,device=D); lo=torch.empty(P,device=D).uniform_(-4.,.6,generator=g) if rate0 is None else torch.full((P,),float(np.log(rate0/(1-rate0))),device=D); ev=0.; LW=torch.zeros(P,device=D); RT=[]
    a=torch.arange(P,device=D); B0=torch.cat([alone(net,Y,V,W),torch.zeros(W+1,device=D)])
    for row in range(Rw):
        if (i0>=n).all(): break
        lo=(lo+step*torch.randn(P,device=D,generator=g)*(1+3*(torch.rand(P,device=D,generator=g)<.1))).clamp(-5.3,1.8); lm,lh=prior(torch.sigmoid(lo))
        with torch.autocast('cuda',dtype=torch.bfloat16): h=net.ctx(window(C,row,W))
        rr=torch.sigmoid(lo)[:,None,None]; jj_=torch.arange(W,device=D)[None,:,None]; pp_=torch.arange(W,device=D)[None,None]; lim=(jj_-pp_*(1-rr)).abs()<=5+.12*pp_+3.5*torch.sqrt(pp_*rr*(1-rr))      # ways of the row with a share of empty places far from the layout's rate are left out
        E=table(net,h,Y,V,i0,W,lim=lim).masked_fill(~lim[...,None],-1e9)-B0[(i0[:,None]+torch.arange(W,device=D)[None]).clamp(max=n)][:,:,None,None]; left=(n-i0)      # videos still to place
        En=E.cpu().numpy(); lmn,lhn=lm.cpu().numpy(),lh.cpu().numpy(); ln=left.cpu().numpy(); kn=k0.cpu().numpy(); Tn=np.full(P,W); fin=ends(En,lmn,lhn,kn,ln,Tn,True); w=torch.logsumexp(torch.as_tensor(fin.reshape(P,-1),device=D),1)+LW; Z=torch.logsumexp(w,0); pr=torch.softmax(w,0); ess=1/(pr**2).sum(); ev+=float(Z-torch.logsumexp(LW,0))
        if ess<P/2: u=(torch.arange(P,device=D)+torch.rand(1,device=D,generator=g))/P; s=torch.searchsorted(pr.cumsum(0),u).clamp(max=P-1); LW=torch.zeros(P,device=D)
        else: s=a; LW=w-Z
        sn=s.cpu().numpy(); q=torch.as_tensor(fin[sn].reshape(P,-1),device=D); e=pick(q,g).cpu().numpy(); j,k=e//KC,e%KC; U=torch.rand(P,W,device=D,generator=g).cpu().numpy(); T=np.full((P,W),-1); ways(En,lmn,lhn,kn,ln,Tn,True,sn,j,k,1.,U,T); T=torch.as_tensor(T,device=D)
        i0,lo,C,pos=i0[s],lo[s],C[s],pos[s]; A_,j_=torch.nonzero(T>=0,as_tuple=True); i=i0[A_]+j_; at=row*W+T[A_,j_]; pos[A_,i]=at; vv=v[i]; C[A_,at+(R+1)*W]=torch.cat([(x[i]/127.5-1)*vv[:,None],vv[:,None]],1); i0=i0+torch.as_tensor(j,device=D); k0=torch.as_tensor(k,device=D); RT.append(float(torch.sigmoid(lo).mean()))
        if verbose: print(row,'%.0f'%ev,int(i0.min()),int(i0.max()),'rate %.2f'%RT[-1],'ess %.0f'%ess,flush=True)
    for q in torch.nonzero(i0<n)[:,0].tolist(): b=int(i0[q]); pos[q,b:]=(int(pos[q,b-1]) if b else -1)+1+torch.arange(n-b,device=D)      # out of rows: the rest follow without gaps
    return pos.cpu().numpy(),ev/np.log(2),np.array(RT),torch.softmax(LW,0).cpu().numpy()
def middle(P_,W):
    """of several layouts the one most like the others (pairs kept within 1)"""
    n=P_.shape[1]; L=[]
    for p in P_: at=np.full(p.max()+1,-1); at[p]=np.arange(n); u=np.where(p>=W,at[np.clip(p-W,0,None)],-1); L.append(u)
    s=[]
    for u in L: i=np.flatnonzero(u>=0); s.append(np.mean([(abs(q[i]-q[u[i]]-W)<=1).mean() for q in P_]))
    return P_[int(np.argmax(s))],max(s)
def packed(x,hid=None):
    n=len(x); x=torch.as_tensor(np.asarray(x).round(),dtype=torch.float32,device=D); v=torch.ones(n,device=D) if hid is None else 1-torch.as_tensor(hid,device=D).float()
    return x,v,torch.cat([torch.full((2,3),127.5,device=D),x,torch.zeros(2,3,device=D)]),torch.cat([torch.zeros(2,device=D),v,torch.zeros(2,device=D)])
def canvas(x,v,pos,W,pad,N):
    P=len(pos); C=torch.zeros(P,N,4,device=D); c=torch.cat([(x/127.5-1)*v[:,None],v[:,None]],1); C.scatter_(1,(pos+pad)[...,None].expand(-1,-1,4),c[None].expand(P,-1,-1)); return C
ROWS=[k for k in range(-R,R+1) if k]
@patient
@torch.no_grad()
def settle(net,x,W,pos,sweeps=4,DM=6,hid=None,seed=1,below=4,space=8,band=14,temp=1.,parts=512,log=None):
    """every row (cut at changing places) is taken out and placed anew, exactly by its probability, given the rows above AND below; at the same time everything below it may move by up to DM columns against everything above.
    pos: P,n (torch or numpy). returns pos; each of the P layouts is a chain of its own"""
    g=torch.Generator(D).manual_seed(seed); x,v,Y,V=packed(x,hid); n=len(x); pos=torch.as_tensor(np.asarray(pos) if not torch.is_tensor(pos) else pos,device=D).long().clone(); P=len(pos); pos=pos-pos[:,:1]; ds=torch.arange(-DM,DM+1,device=D); nd=len(ds); T=W+DM; pad=(R+1)*W+M+W; a_=None
    for it in range(sweeps):
        moved=[]
        for ph in torch.randperm(space,device=D,generator=g).tolist():
            N=int(pos.max())+1; tail=(R+below+2)*W+2*M+2*DM; C=canvas(x,v,pos,W,pad,N+pad+tail); st0=ph*W+int(torch.randint(0,W,(1,),device=D,generator=g))-W; st=torch.arange(st0,N,space*W,device=D); B=len(st)
            Pi=torch.arange(P,device=D)[:,None].expand(-1,B).reshape(-1); A0=st[None].expand(P,-1).reshape(-1); i0=torch.searchsorted(pos,st[None].expand(P,-1).contiguous()).reshape(-1); i1=torch.searchsorted(pos,(st+W)[None].expand(P,-1).contiguous()).reshape(-1); J=i1-i0
            use=J>0; Pi,A0,i0,i1,J=Pi[use],A0[use],i0[use],i1[use],J[use]; newd=torch.zeros(len(Pi),dtype=torch.long,device=D)
            cum=torch.zeros(P,N+1,device=D); cum.scatter_add_(1,pos+1,torch.ones_like(pos,dtype=torch.float32)); cum=cum.cumsum(1); lo_=(A0-W).clamp(0,N); hi_=(A0+2*W).clamp(0,N); tot=(hi_-lo_).float().clamp_min(1); hh=cum[Pi,hi_]-cum[Pi,lo_]; rate=((tot-hh+1.5)/(tot+15)).clamp(.003,.85)
            prev=torch.where(i0>0,pos[Pi,(i0-1).clamp_min(0)],torch.full_like(i0,-9)); k0=(A0-prev-1).clamp(0,KC-1); nxt=torch.where(i1<n,pos[Pi,i1.clamp(max=n-1)],torch.full_like(i1,10**7)); e=nxt-(A0+W); newpos=pos.clone(); res=[]
            for s0 in range(0,len(Pi),max(1,parts//nd)):
                q=slice(s0,s0+max(1,parts//nd)); pi,a0,i0_,J_,r_,k_,e_=Pi[q],A0[q],i0[q],J[q],rate[q],k0[q],e[q]; b=len(pi); bi=torch.arange(b,device=D)[:,None].expand(-1,nd).reshape(-1); dl=ds[None].expand(b,-1).reshape(-1); okd=(J_[bi]<=W+dl)&((e_[bi]<10**6)|(dl==0)); bi,dl=bi[okd],dl[okd]; m=len(bi); LL=(2*R+0)*0
                def line(off):      # off: K,cols relative to the block's start -> colours of the changed line, block empty
                    o=off[None].expand(m,-1,-1); q_=torch.where(o<0,o,o-dl[:,None,None]); em=(o>=0)&(o<W+dl[:,None,None]); ab=a0[bi][:,None,None]+q_+pad; bad=em|(ab<0)|(ab>=C.shape[1]); return C[pi[bi][:,None,None],ab.clamp(0,C.shape[1]-1)]*(~bad)[...,None]
                cols=torch.arange(-M,T+M,device=D); off=torch.tensor(ROWS,device=D)[:,None]*W+cols[None]
                with torch.autocast('cuda',dtype=torch.bfloat16): h=net.ctx(line(off).permute(0,3,1,2)).float()
                Jm=int(J_.max()); lm,lh=prior(r_[bi]); jl=torch.arange(Jm,device=D)[None,:,None]; pl=torch.arange(T,device=D)[None,None]; frac=(W+dl)[:,None,None]/J_[bi][:,None,None].clamp_min(1)
                old=(pos[pi[bi][:,None],(i0_[bi][:,None]+torch.arange(Jm,device=D)[None]).clamp(max=n-1)]-a0[bi][:,None])[:,:,None]; lim=(jl<J_[bi][:,None,None])&(pl<(W+dl)[:,None,None])&(pl-jl<=(W+dl-J_[bi])[:,None,None])&((pl-old>=-band+dl.clamp(max=0)[:,None,None])&(pl-old<=band+dl.clamp(min=0)[:,None,None]))
                E=table2(net,h,Y,V,i0_[bi],Jm,T,lim)
                mi=torch.arange(m,device=D); En=E.cpu().numpy(); lmn,lhn,kn,Jn,Tm=[v_.cpu().numpy() for v_ in (lm,lh,k_[bi],J_[bi],W+dl)]; fin=ends(En,lmn,lhn,kn,Jn,Tm,False)[np.arange(m),Jn]
                endw=torch.where((e_[bi]==0)[:,None],lh,torch.where((e_[bi]<10**6)[:,None],lm,torch.zeros_like(lm))); fin=torch.as_tensor(fin,device=D)+endw; Z=torch.logsumexp(fin,1)
                if DM and below:    # the rows below, judged by the rows above the block, moved by dl
                    cb=torch.arange(-M,W+M,device=D)
                    for rr in range(below):
                        base=W+dl+rr*W; o=(torch.tensor(ROWS[:R],device=D)[:,None]*W+cb[None])[None]+base[:,None,None]; q_=torch.where(o<0,o,o-dl[:,None,None]); em=(o>=0)&(o<W+dl[:,None,None]); own=(o>=base[:,None,None]); ab=a0[bi][:,None,None]+q_+pad; bad=em|own|(ab<0)|(ab>=C.shape[1]); X=C[pi[bi][:,None,None],ab.clamp(0,C.shape[1]-1)]*(~bad)[...,None]; X=torch.cat([X,torch.zeros_like(X)],1)
                        with torch.autocast('cuda',dtype=torch.bfloat16): hb=net.ctx(X.permute(0,3,1,2)).float()
                        Z=Z+fixed_row(net,hb,Y,V,pos,pi[bi],a0[bi]+W+rr*W,W,n)
                U=torch.full((b,nd),-1e9,device=D); U[bi,dl+DM]=Z/temp; ch=pick(U,g); ref=torch.full((b,nd),-1,dtype=torch.long,device=D); ref[bi,dl+DM]=mi; c=ref[torch.arange(b,device=D),ch]; d=dl[c]; newd[q]=d
                k=pick(fin[c]/temp,g).cpu().numpy(); cn=c.cpu().numpy(); Tn=np.zeros((b,Jm),np.int64); ways(En,lmn,lhn,kn,Jn,Tm,False,cn,Jn[cn],k,temp,torch.rand(b,T,device=D,generator=g).cpu().numpy(),Tn); assert (Tn>=0).all(),'path'; Tn=torch.as_tensor(Tn,device=D)
                bb,jj=torch.nonzero(torch.arange(Jm,device=D)[None]<J_[:,None],as_tuple=True); newpos[pi[bb],i0_[bb]+jj]=a0[bb]+Tn[bb,jj]
            sh=torch.zeros(P,n+1,dtype=torch.long,device=D); sh.scatter_add_(0+1,i1[None].reshape(1,-1).expand(1,-1)*0+i1[None],torch.zeros_like(newd)[None]) if 0 else sh.index_put_((Pi,i1),newd,accumulate=True)
            pos=newpos+sh.cumsum(1)[:,:n]; assert (pos[:,1:]>pos[:,:-1]).all(),'order'; pos=pos-pos[:,:1]; moved.append(newd.abs().float().mean())
        if log: log(it,pos,float(torch.stack(moved).mean()))
    return pos
def table2(net,h,Y,V,i0,J,T,lim,chunk=1<<17):
    j=torch.arange(J,device=D); ix=(i0[:,None]+j[None]).clamp(max=len(Y)-3)+2; y,y1,y2,v,v1,v2=Y[ix],Y[ix-1],Y[ix-2],V[ix],V[ix-1],V[ix-2]; E=torch.zeros(len(h),J,T,KC,device=D); E.masked_fill_(~lim[...,None],-1e9); I=(lim&(v>0)[:,:,None]).nonzero()
    with torch.autocast('cuda',dtype=torch.bfloat16):
        l=torch.stack([net.left(y1,v1,y2,v2,torch.full_like(ix,k)) for k in range(KC)],2)
        for s in range(0,len(I),chunk): a,b,c=I[s:s+chunk].T; E[a,b,c]=logp(net.params(h[a,c][:,None],l[a,b]),y[a,b][:,None]).float()
    return E
def fixed_row(net,h,Y,V,pos,pi,start,W,n):
    """log probability of the videos now standing in the W places from `start` on, as they stand. h: context by column"""
    i0=torch.searchsorted(pos[pi],start[:,None])[:,0]; ix=i0[:,None]+torch.arange(W,device=D)[None]; ok=ix<n; ix=ix.clamp(max=n-1); p=pos[pi[:,None],ix]-start[:,None]; ok&=(p<W)&(p>=0); pv=pos[pi[:,None],(ix-1).clamp_min(0)]; k=(pos[pi[:,None],ix]-pv-1).clamp(0,KC-1); a,b=ok.nonzero(as_tuple=True); t=ix[a,b]+2
    with torch.autocast('cuda',dtype=torch.bfloat16): q=net.params(h[a,p[a,b]],net.left(Y[t-1],V[t-1],Y[t-2],V[t-2],k[a,b]))
    o=torch.zeros(len(pi),device=D); o.index_add_(0,a,logp(q,Y[t]).float()*V[t]); return o
@patient
@torch.no_grad()
def evidence_of(net,x,W,pos,hid=None):
    """log2 probability of the colours in given layouts, each row by the rows above, against no rows; the empty places are not counted"""
    x,v,Y,V=packed(x,hid); n=len(x); pos=torch.as_tensor(np.asarray(pos) if not torch.is_tensor(pos) else pos,device=D).long(); pos=pos-pos[:,:1]; P=len(pos); N=int(pos.max())+1; C=canvas(x,v,pos,W,0,N+2*W); C=torch.cat([torch.zeros(P,(R+1)*W,4,device=D),C],1); o=torch.zeros(P,device=D)-alone(net,Y,V,W).sum(); pi=torch.arange(P,device=D)
    for r in range(N//W+1):
        X=window_up(C,r,W)
        with torch.autocast('cuda',dtype=torch.bfloat16): h=net.ctx(X).float()
        o+=fixed_row(net,h,Y,V,pos,pi,torch.full((P,),r*W,device=D),W,n)
    return (o/np.log(2)).cpu().numpy()
def window_up(C,row,W):
    pos=torch.arange(-M,W+M,device=D); I=(row+R+1)*W+torch.tensor(ROWS[:R],device=D)[:,None]*W+pos[None]; own=I>=(row+R+1)*W; X=C[:,I]*(~own)[None,...,None]; return torch.cat([X,torch.zeros_like(X)],1).permute(0,3,1,2)
def rows_fixed(net,x,W,pos,hid=None,phase=0):
    """log probability of every video in one layout, its whole row hidden, from rows above and below. pos: n"""
    xx,v,Y,V=packed(x,hid); n=len(xx); pos=torch.as_tensor(np.asarray(pos),device=D).long(); pos=pos-pos[0]; N=int(pos.max())+1; pad=(R+2)*W; C=canvas(xx,v,pos[None],W,pad,N+2*pad+2*W)[0]; st=torch.arange(-phase,N,W,device=D); cols=torch.arange(-M,W+M,device=D); I=pad+st[:,None,None]+torch.tensor(ROWS,device=D)[None,:,None]*W+cols[None,None]; own=(I>=pad+st[:,None,None])&(I<pad+st[:,None,None]+W)
    with torch.autocast('cuda',dtype=torch.bfloat16): h=torch.cat([net.ctx((C[i]*(~o)[...,None]).permute(0,3,1,2)) for i,o in zip(I.split(64),own.split(64))]).float()
    r=(pos+phase)//W; c=(pos+phase)%W; H=h[r,c]; k=torch.cat([torch.zeros(1,dtype=torch.long,device=D),pos[1:]-pos[:-1]-1]).clamp(0,KC-1); return H,k,Y,V
@patient
@torch.no_grad()
def reorder(net,x,W,pos,hid=None,prior=-3.2,reach=1,rounds=3,phases=(0,50)):
    """which neighbours in the order should change places, the places themselves kept. Judged by the rows above and below; prior: log odds of a change. returns order o: place k is taken by video o[k]"""
    n=len(x); o=np.arange(n); x=np.asarray(x); hid=np.zeros(n,bool) if hid is None else hid
    for it in range(rounds):
        for par in range(reach*2+2):
            L=0
            for ph in phases:
                H,k,Y,V=rows_fixed(net,x[o],W,pos,hid[o],ph); t=torch.arange(n,device=D)+2
                def lp(Ya,Va):        # Ya: function giving the colours at place t+d
                    q=net.params(H,net.left(Ya(-1),Va(-1),Ya(-2),Va(-2),k)); return logp(q,Ya(0)).float()*Va(0)
                with torch.autocast('cuda',dtype=torch.bfloat16):
                    base=lp(lambda d:Y[t+d],lambda d:V[t+d]); step=reach*2+2 if reach>1 else 4; a=torch.arange(par,n-1,step,device=D); m=torch.arange(n+4,device=D); m[a+2],m[a+3]=a+3,a+2; new=lp(lambda d:Y[m[t+d]],lambda d:V[m[t+d]])
                df=torch.cat([new-base,torch.zeros(4,device=D)]); L=L+sum(df[a+j] for j in range(4))/len(phases)
            y=(L+prior>0)&(V[a+2]>0)&(V[a+3]>0); g=a[y].cpu().numpy(); o[g],o[g+1]=o[g+1].copy(),o[g].copy()
    return o
