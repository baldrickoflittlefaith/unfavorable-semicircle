"""Question 2: NEO's restored 30 seconds against every soundtrack at 1/8 to 8 times.  python -B neo_search.py WORK > WORK/log    WORK/plants.tsv from neo_plant.py. Writes WORK/hits.npz. A second word: planted copies only"""
import sys,subprocess,threading,queue,time,numpy as np,torch
from scipy.fft import next_fast_len
W=sys.argv[1]; torch.set_num_threads(1); G=torch.device("cuda"); torch.cuda.set_per_process_memory_fraction(.19); SR=16000; T0=time.time(); NB=60; ED=np.geomspace(200,200*2**5,NB+1); QS=np.exp(np.arange(-139,140)*.015); NEO="analysis/unstretched/neo-restored-whole.mp3"; O="one-offs/second-channel/"
def dec(f,ch,*a): return ["ffmpeg","-nostdin","-v","error","-threads","1",*a,"-i",f,"-map","0:a:0","-ac",str(ch),"-ar",str(SR),"-f","s16le","-"]
def read(f,ch,*a): return np.frombuffer(subprocess.run(dec(f,ch,*a),stdout=subprocess.PIPE).stdout,"<i2").reshape(-1,ch).astype(np.float32)/32768
def power(x,hop,win=1024,rows=None):
    "x on the card -> rows x bands, a row every hop samples (hop may be a fraction)"
    n=int((len(x)-win)/hop)+1
    if n<1: return torch.zeros(0,NB,device=G)
    st=torch.tensor((np.arange(n)*hop).astype(np.int64),device=G); w=torch.hann_window(win,device=G); i=torch.arange(win,device=G); lo=np.clip((ED[:-1]*win/SR).round().astype(int),1,win//2); hi=np.maximum(np.clip((ED[1:]*win/SR).round().astype(int),1,win//2+1),lo+1); lo,hi=torch.tensor(lo,device=G),torch.tensor(hi,device=G); o=[]
    B=max(1,(1<<23)//win)
    for a in range(0,n,B): P=torch.fft.rfft(x[st[a:a+B,None]+i]*w).abs().square_(); c=torch.nn.functional.pad(P.double().cumsum(1),(1,0)); o.append(((c[:,hi]-c[:,lo])/(hi-lo)).float()*(1024/win))
    return torch.cat(o)
def rm(a,h): c=torch.nn.functional.pad(a.double().cumsum(0),(0,0,1,0)); i=torch.arange(len(a),device=G); lo=(i-h).clamp(min=0); hi=(i+h+1).clamp(max=len(a)); return ((c[hi]-c[lo])/(2*h+1)).float()
def feat(E,h):
    on=(E.mean(1,keepdim=True)>1e-4).float(); Y=torch.log(E+1e-6); k=rm(on,h).clamp(min=1e-3); Y=(Y-rm(Y*on,h)/k)*on; Y=Y-Y.mean(1,keepdim=True); s=torch.sqrt(rm(Y*Y,4*h)/rm(on,4*h).clamp(min=1e-3)); return (Y/(s+.1)).clamp(-3,3)*on
REG={"fast":(20,60),"slow":(4,24)}                             # rows a second, half width of the running mean in rows
def rows(x,reg):
    if reg=="fast": return power(x,SR/20)
    E=power(x,SR/20); n=len(E)//5; return E[:n*5].reshape(n,5,NB).mean(1)
def tape(x,q):
    k0=int(len(x)*q); n=1<<19; m=next_fast_len(int(n*q)//2*2); m+=m%2; X=torch.fft.rfft(torch.nn.functional.pad(x,(0,n-len(x)))); Y=torch.zeros(m//2+1,dtype=X.dtype,device=G); k=min(len(X),len(Y)); Y[:k]=X[:k]; return torch.fft.irfft(Y,m)[:k0]*(m/n)
def query(x,q,mode,reg):
    if mode=="tape": E=rows(tape(x,q),reg)
    else: r=REG[reg][0]; E=power(x,SR/(20*q),max(1024,int(SR/(20*q)))); E=E if reg=="fast" else E[:len(E)//5*5].reshape(-1,5,NB).mean(1)
    F=feat(E,REG[reg][1]); L=int(30.*q*REG[reg][0]/3); s=max(0,(len(F)-3*L)//2); return F[s:s+3*L].reshape(3,-1,NB) if len(F)>=3*L else None
def main():
    n=read(NEO,2); Qr=[("NEO left",NEO,n[:,0]),("NEO right",NEO,n[:,1])]; al=[l.rstrip("\n").split("\t") for l in open("analysis/side-difference/list.tsv")]
    al=[r for r in al if not any(m in r[4] for m in ("MOTH 10-","MOTH 47-","MOTH 55-","NEO"))]; rng=np.random.default_rng(29)
    Qr.append(("REDLOC",O+"REDLOC-xYmtkMeqjxk.webm",read(O+"REDLOC-xYmtkMeqjxk.webm",1,"-ss","40","-t","30.3")[:,0])); Qr.append(("RATE","one-offs/stabilitory-newing/RATE.webm",read("one-offs/stabilitory-newing/RATE.webm",1,"-ss","60","-t","30.3")[:,0]))
    for i in rng.permutation(len(al)):
        if len(Qr)==12: break
        r=al[i]; 
        if float(r[1])<120 or "sources/" in r[4] or "archive-org/unfavorable-semicircle-archive" in r[4]: continue
        x=read(r[4],1,"-ss","%.1f"%rng.uniform(5,min(float(r[1]),1500)-40),"-t","30.3")[:,0]
        if len(x)<30.2*SR or (np.abs(x.reshape(-1)[:480000].reshape(300,-1)).max(1)>.003).mean()<.7: continue
        Qr.append((r[4].split("/")[-1][:24],r[4],x))
    print("queries",[q[0] for q in Qr],flush=True)
    # templates by group of speeds
    grp=[]; spec=[(k,m,d,u) for k in range(len(Qr)) for m in (0,1) for d in (0,1) for u in ((0,1) if k<2 else (0,))]
    xs=[torch.tensor(q[2],device=G) for q in Qr]
    for g0 in range(0,len(QS),12):
        ix=range(g0,min(g0+12,len(QS))); reg="fast" if QS[g0]<1 else "slow"; A=[]; info=[]; L=[]
        for iq in ix:
            q=QS[iq]
            for k,m,d,u in spec:
                if d==0 and u==0: F=query(xs[k],q,("tape","tempo")[m],reg); base=F
                T=base; T=T.flip(0).flip(1) if d else T; T=T.flip(2) if u else T; A.append(T); info.append((k,iq,m,d,u)); L.append(T.shape[1])
        M=max(L); P=torch.zeros(len(A),3,M,NB,device=G)
        for i,T in enumerate(A): P[i,:,:L[i]]=T/T.square().sum((1,2),keepdim=True).sqrt().clamp(min=1e-3)
        grp.append((reg,P.reshape(len(A)*3,-1).half().cpu(),np.array(L),np.array(info),M)); 
    print("templates",sum(len(g[1]) for g in grp),"%.0f s"%(time.time()-T0),flush=True); del xs; torch.cuda.empty_cache()
    pl=[l.rstrip("\n").split("\t") for l in open(W+"/plants.tsv")]; items=[r[:5] for r in pl]+([] if len(sys.argv)>2 else sorted(al,key=lambda r:float(r[1]))); Qu=queue.Queue(3)
    def worker():
        for r in items:
            ch=min(2,int(r[2])); p=subprocess.Popen(["nice"]+dec(r[4],ch),stdout=subprocess.PIPE); part=0
            while True:
                b=p.stdout.read(SR*2*ch*3000)                 # 50 minutes at a time
                if not b: break
                Qu.put((r,part,np.frombuffer(b[:len(b)//(2*ch)*2*ch],"<i2").reshape(-1,ch))); part+=1
            p.wait(); Qu.put((r,-1,None))
        Qu.put(None)
    threading.Thread(target=worker,daemon=True).start(); H={}; tail=None; sil=0; res=[]; names=[]; loud=0; sec=0
    def new(): return [np.zeros((len(g[2]),4),np.float32) for g in grp]     # best in line, its second, best third, its second
    while True:
        it=Qu.get()
        if it is None: break
        r,part,x=it
        if part==-1:
            sec+=float(r[1])
            if loud: res.append(np.concatenate(best)); names.append(r)
            else: sil+=1; print("silent",r[4].split("/")[-1])
            if len(names)%25==0: print("%.0f s"%(time.time()-T0),len(names),"soundtracks, %.1f h"%(sec/3600),flush=True); np.savez(W+"/hits.npz",res=np.array(res),names=np.array(names),info=np.concatenate([g[3] for g in grp]),queries=np.array([q[:2] for q in Qr]),speeds=QS)
            continue
        if part==0: best=new(); tail=None; loud=0; off=0
        x=x.astype(np.float32)/32768; keep=x[-SR*260:]; y=np.concatenate([tail,x]) if tail is not None else x; t0=off-(len(tail)/SR if tail is not None else 0); off+=len(x)/SR; tail=keep
        if np.abs(y).max()<.0003: continue
        loud=1; chs=[y[:,0]] if y.shape[1]==1 or np.abs(y[:,0]-y[:,1]).max()<.002 else [y[:,0],y[:,1]]
        for c in chs:
            xg=torch.tensor(c,device=G); FF={}
            for reg in REG: E=rows(xg,reg); FF[reg]=feat(E,REG[reg][1]) if len(E)>8 else None
            for gi,(reg,P,L,info,M) in enumerate(grp):
                F=FF[reg]
                if F is None: continue
                n=len(F); Lt=torch.tensor(L,device=G); mn=int(L.min()); 
                if n<mn*3: continue
                Fp=torch.nn.functional.pad(F,(0,0,0,M)); e=torch.nn.functional.pad(F.square().sum(1).double().cumsum(0),(1,M)); e[n+1:]=e[n]; e2=torch.nn.functional.pad(F.square().sum(1).double().square().cumsum(0),(1,M)); e2[n+1:]=e2[n]; Pg=P.to(G); Ls=np.unique(L); V=torch.zeros(len(P),n,device=G,dtype=torch.float16); B=max(256,(1<<27)//(M*NB*2)//4)
                U=Fp.unfold(0,M,1)                            # positions x bands x M
                for a in range(0,n,B): V[:,a:a+B]=(U[a:min(a+B,n)].transpose(1,2).reshape(-1,M*NB).half()@Pg.T).T
                for l in Ls:
                    l=int(l); ii=np.flatnonzero(L==l); en=(e[l:l+n]-e[:n]); q4=(e2[l:l+n]-e2[:n]); ok=(en*en/(l*q4).clamp(min=1e-6)>=.25)&(torch.arange(n,device=G)+l<=n); nm=(ok/en.clamp(min=.3*l*NB*.5).sqrt()).float(); t=1+int(.01*l); it3=torch.tensor(ii,device=G)
                    v=V.reshape(-1,3,n)[it3].float()*nm; s1,p1=v.amax(1).max(1); z=torch.nn.functional.max_pool1d(v,2*t+1,1,t); m=n-2*l
                    if m>0: s3,p3=((z[:,0,:m]+z[:,1,l:l+m]+z[:,2,2*l:2*l+m])/3).max(1)
                    else: s3,p3=torch.zeros_like(s1),p1
                    N=torch.stack([s3,p3/REG[reg][0]+t0,s1,p1/REG[reg][0]+t0],1).cpu().numpy(); b=best[gi]
                    w=N[:,0]>b[ii,0]; b[ii[w],:2]=N[w,:2]; w=N[:,2]>b[ii,2]; b[ii[w],2:]=N[w,2:]
                del V,Pg,U
    np.savez(W+"/hits.npz",res=np.array(res),names=np.array(names),info=np.concatenate([g[3] for g in grp]),queries=np.array([q[:2] for q in Qr]),speeds=QS); print("done: %d soundtracks with sound, %d silent, %.1f h, %.0f s"%(len(names),sil,sec/3600,time.time()-T0))
main()
