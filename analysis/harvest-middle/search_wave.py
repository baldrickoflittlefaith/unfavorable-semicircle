"""Is the read middle in any soundtrack? The wave test of analysis/harvest-elsewhere/wavetest.py on a graphics card (torch, under 2 GB). HE=folder with w/*.f32; python search_wave.py LIST read.npy > OUT.tsv
Row: soundtrack, side, piece, speed, direction, score, place s. Pieces of 10 s: mid = 174.5 to 311 s of the read layer; early, late = the known tone recordings read the same way (controls)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","harvest-elsewhere")); from lib import *; import torch,time
torch.cuda.set_per_process_memory_fraction(.16); torch.set_num_threads(1); D="cuda"; r=np.load(sys.argv[2]).astype(float); T=[]; SR=44100
SEC={"mid":(174.5,311),"early":(146,173),"late":(313,343)} if os.environ.get("PLAY") else {"mid":(174.5,311),"early":(10,170),"late":(350,470)}
for nm,(a,b) in SEC.items():
    x=r[int(a*SR):int(b*SR)]; x=x-x.mean()
    for q in (1,2.0503,1.6,2,2.205,4.41,8.82,9.6):
        n=int(round(len(x)/SR/q*R)); y=resample(x,n); m=max(n,2*NP); y=np.pad(y,(0,m-n)); y=irfft(flat(rfft(y),m),m); y=env(y,.05*y[:n].std()); y[n:]=0
        for i in range(0,max(1,n-NP//2),NP): s=y[i:i+NP].astype(np.float32); T.append(("%s@%.1f"%(nm,i/R*q),q,np.pad(s,(0,NP-len(s)))/np.linalg.norm(s)))
F=[torch.fft.rfft(torch.tensor(np.stack([v for t in T[k:k+16] for v in (t[2],t[2][::-1].copy())]),device=D),N).conj() for k in range(0,len(T),16)]; print(len(T),"pieces",file=sys.stderr); t0=time.time()
for l in open(sys.argv[1]):
    k,_,ch,_,nm=l.rstrip("\n").split("\t"); p=W+"w/%s.f32"%k; ch=min(2,int(ch))
    x=np.memmap(p,np.float32,"r").reshape(-1,ch) if os.path.exists(p) and os.path.getsize(p) else np.zeros((0,ch),np.float32); B={}
    for i in range(0,max(len(x)-NP//2,1),HOP):
        g=np.array(x[i:i+N],np.float32); g=np.pad(g,((0,N-len(g)),(0,0))); S=[("L",clean(g[:,0]))]
        if ch==2 and np.abs(g[:,0]-g[:,1]).max()>.002: S+=[("R",clean(g[:,1])),("D",clean(residue(g[:,0],g[:,1])) if min(g[:,0].std(),g[:,1].std())>1e-5 else None)]
        for c,y in S:
            if y is None: continue
            e=np.cumsum(np.r_[0.,y.astype(float)**2]); e=np.r_[e[NP:]-e[:-NP],np.full(NP-1,1e12)][:N]; e=torch.tensor(1/np.sqrt(np.maximum(e,.02*NP)),dtype=torch.float32,device=D); X=torch.fft.rfft(torch.tensor(y,device=D)); V=[];J=[]
            for f in F: v,j=(torch.fft.irfft(X*f,N).abs()*e).max(1); V.append(v);J.append(j)
            V=torch.cat(V).cpu().numpy(); J=torch.cat(J).cpu().numpy()
            for a in range(len(V)):
                if V[a]>B.get((c,a),(0,))[0]: B[c,a]=(float(V[a]),(i+int(J[a]))/R)
    if not B: print(k,"-","silent",0,"f",0,0,sep="\t")
    for (c,a),(v,pl) in B.items(): print(k,c,T[a//2][0],"%g"%T[a//2][1],"fb"[a%2],"%.4f"%v,"%.4f"%pl,sep="\t")
    print(k,"%.0f s"%(time.time()-t0),nm[-40:],file=sys.stderr,flush=True)
