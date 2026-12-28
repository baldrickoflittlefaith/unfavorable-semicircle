"""Pass H: single short sounds.  SPEED=work python -B all_hits.py OUT.tsv [longest s]     Speeds 1.03 to 9 in 3% steps. Every start of a sound (up to 3 a second) in every soundtrack of 2 s to 20 min; sides, not differences.
 Picture: 0.2 s of the fast copy from the start, 16 moments x 48 pitches (200 to 3,800 Hz), log power less the soundtrack's average at each pitch.
 The best 400 pairs (but no more than 4 and twice the number of its starts) of starts of each slow side against the others, the best 400 against the same soundtracks turned backwards (luck), and the best 200 inside the same video, go to the wave: 0.2 s evened by its own spectrum, speeds +-2% in 0.1% steps, places +-25 ms.
 Row: luck|real, slow ID, side, s, fast ID, side, s, speed, picture score, wave score, wave score 1% off (highest), """
from all_lib import *
MAXS=float(sys.argv[2]) if len(sys.argv)>2 else 1200; QH=np.exp(np.arange(1,75)*.03); ed=np.geomspace(200,3800,49); H=.0125; NT=int(os.environ.get('NT','16')); CAP=int(os.environ.get('CAP','400')); ONLY=os.environ.get('ONLY','')      # NT=12: sounds of 0.15 s
def stft(x,q,starts,av=None):
    """log power at NT moments from each start (points), window 32 ms x q"""
    nf=max(64,int(256*q)); w=torch.hann_window(nf,device=G); f=np.arange(nf//2+1)*8000*q/nf; lo=np.searchsorted(f,ed[:-1]); hi=np.maximum(np.searchsorted(f,ed[1:]),lo+1); lo=torch.tensor(np.minimum(lo,nf//2),device=G); hi=torch.tensor(np.minimum(hi,nf//2+1),device=G); y=torch.nn.functional.pad(x,(nf,nf+int(NT*H*8000*q)+8)); o=[]
    off=(torch.arange(NT,device=G)*H*8000*q).long(); i=torch.arange(nf,device=G)-nf//4+nf; B=max(1,(1<<24)//(nf*NT))
    for a in range(0,len(starts),B): p=starts[a:a+B,None,None]+off[None,:,None]+i; P=torch.fft.rfft(y[p]*w,dim=2).abs().square(); c=torch.nn.functional.pad(P.cumsum(2),(1,0)); o.append(torch.log((c[...,hi]-c[...,lo])/(hi-lo)*(256/nf)+1e-6))
    return torch.cat(o)
def onsets(x):
    n=(len(x)-256)//40
    if n<20: return torch.zeros(0,dtype=torch.long,device=G)
    w=torch.hann_window(256,device=G); L=torch.cat([torch.log(torch.fft.rfft(x[a*40:(min(a+20000,n)-1)*40+256].unfold(0,256,40)*w).abs().square()[:,4:124].reshape(-1,24,5).mean(2)+1e-5) for a in range(0,n,20000)]); d=torch.zeros(len(L),device=G); d[4:-4]=(L[8:]-L[:-8]).clamp(min=0).mean(1); m=torch.nn.functional.max_pool1d(d[None],21,1,10)[0]; k=torch.nonzero((d==m)&(d>.35))[:,0]; k=k[d[k].argsort(descending=True)][:int(3*len(x)/8000)+1]; return (k.sort()[0]+1)*40+128
def norm(D): D=D-D.mean((1,2),keepdim=True); D=D.clamp(-4,4).flatten(1); return D/D.norm(dim=1,keepdim=True).clamp(min=5)
M=[m for m in meta() if 2<=m[1]<=MAXS and "JALVINSACH" not in m[4] and "ctl" not in m[0] and (not ONLY or any(w in m[4] for w in ONLY.split(",")))]; T=[];ON=[]; X={}
for k,sec,ch,d,f in M:
    for c,x in channels(k,ch,d):
        if c=="D": continue
        x=torch.tensor(np.asarray(x,"f4"))
        if x.abs().max()<1e-4: continue
        X[k,c]=x.half()
        for rev in (0,1):
            y=x.to(G); y=y.flip(0) if rev else y; s=onsets(y)
            if not len(s): continue
            D=stft(y,1.,s); av=D.mean((0,1)); T.append(norm(D-av).half()); ON.append((k,c,rev,s.cpu().numpy(),av))
OW=torch.cat([torch.full((len(o[3]),),i) for i,o in enumerate(ON)]).to(G); OS=np.concatenate([o[3] for o in ON]); T=torch.cat(T); REV=torch.tensor([o[2] for o in ON],device=G)[OW]; idn=sorted({o[0] for o in ON}); IDN=torch.tensor([idn.index(o[0]) for o in ON],device=G)[OW]
print("sides",len(ON)//2,"starts",len(T),"(half of them backwards) %.0f s"%(time.time()-T0),flush=True); out=open(sys.argv[1],"w"); npair=0
def wave(k,c,s,q,k2,c2,rev,s2):
    """best likeness near the lead, and the best at 0.8 to 1.2% off that speed at the same place"""
    y=X[k2,c2]; y=y.flip(0) if rev else y; n=100*NT; b=y[max(0,s2-240-128):max(0,s2-240-128)+n+640].to(G).float()
    if len(b)<n+640: b=torch.nn.functional.pad(b,(0,n+640-len(b)))
    a0=max(0,int(s-128*q-800*q)); L=int((n+1600)*q*1.05); a=X[k,c][a0:a0+L].to(G).float(); a=torch.nn.functional.pad(a,(0,L-len(a))); i0=(s-128*q-a0); dq=torch.arange(-20,21,device=G)*.001; g=(i0+torch.arange(n,device=G)[None]*(q*(1+dq))[:,None])
    kk=int(6*np.ceil(q)); m=g.long(); t=torch.arange(-kk,kk+1,device=G); ix=(m[...,None]+t); u=ix-g[...,None]; fc=1/q; h=torch.sinc(u*fc)*fc*(.5+.5*torch.cos(np.pi*(u/(kk+1)).clamp(-1,1))); A=(a[ix.clamp(0,L-1)]*h*((ix>=0)&(ix<L))).sum(2)
    P=4096; FA=torch.fft.rfft(A-A.mean(1,keepdim=True),P); FB=torch.fft.rfft(b-b.mean(),P); e=torch.sqrt(torch.nn.functional.avg_pool1d(FA[20:21].abs().square()[None],41,1,20,count_include_pad=False)[0,0])+1e-9; e=1/(e+.02*e.max()); e[:int(80/8000*P)]=0; za=torch.fft.irfft(FA*e,P); za=za[:,:n]; zb=torch.fft.irfft(FB*e,P)[:len(b)]
    r=torch.fft.irfft(torch.fft.rfft(za,P).conj()*torch.fft.rfft(zb,P),P)[:,:641]; c_=torch.nn.functional.pad(zb.double().square().cumsum(0),(1,0)); r=(r/((c_[n:]-c_[:-n])[:641].clamp(min=1e-9).sqrt().float()*za.norm(dim=1,keepdim=True).clamp(min=1e-9))).abs(); v=r.max(1)[0]; i=int(v.argmax()); off=[float(v[j]) for j in (i-12,i-11,i-10,i-9,i+9,i+10,i+11,i+12) if 0<=j<41]; return float(v[i]),max(off),q*(1+float(dq[i])),(int(r[i].argmax())+max(0,s2-368)+128)/8000
for n,(k,c,rev,s,av) in enumerate(ON):
    if rev or n<2*int(os.environ.get("FROM","0")): continue
    x=X[k,c].to(G).float(); st=torch.tensor(s,device=G); me=IDN==idn.index(k); C=[]
    for q in QH:
        if len(x)<.2*8000*q: break
        A=stft(x,float(q),st); A=norm(A-A.mean((0,1))).half(); torch.cuda.empty_cache()      # less the slow one's own average at this speed
        for a in range(0,len(A),384):
            r=(A[a:a+384]@T.T).float(); npair+=r.numel()
            for w,mask,m in ((0,(REV==0)&~me,CAP//10),(1,REV==1,CAP//10),(2,(REV==0)&me,CAP//20)):
                z=torch.where(mask[None],r,torch.tensor(-1.,device=G)); v,j=z.max(1); t=v.topk(min(m,len(v)))[1]; C+=[(w,float(v[i]),int(s[a+int(i)]),int(j[i]),float(q)) for i in t.tolist()]
    for w,m in ((0,CAP),(1,CAP),(2,CAP//2)):
        got=set(); lst=[]
        for z in sorted([z for z in C if z[0]==w],key=lambda z:-z[1]):      # one speed (the best, others at least 6% away) for each pair of starts
            if any((z[2],z[3],round(np.log(z[4])/.03)+d) in got for d in (-1,0,1)): continue
            got.add((z[2],z[3],round(np.log(z[4])/.03))); lst.append(z)
            if len(lst)>=min(m,4+2*len(s)): break
        for ww,v,s1,j,q in lst:
            o=ON[int(OW[j])]; W_=wave(k,c,s1,q,o[0],o[1],o[2],int(OS[j])); out.write("%s\t%s\t%s\t%.3f\t%s\t%s\t%.3f\t%.4f\t%.3f\t%.3f\t%.3f\n"%(("other","luck","same")[w],k,c,s1/8000,o[0],o[1],W_[3],W_[2],v,W_[0],W_[1]))
    out.flush()
    if n%20==0: print(n//2,"of",len(ON)//2,"%.0f s"%(time.time()-T0),flush=True)
print("pairs of starts x speeds",npair)
