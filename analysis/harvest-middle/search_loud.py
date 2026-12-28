"""Loudness by pitch at every speed from 1/20 to 20, as analysis/harvest-elsewhere/speed.py, on a graphics card. HE=folder with f/*.npz; python search_loud.py LIST read.npy > OUT.tsv
Row: soundtrack, side, range, piece, direction, score, place s, speed (best speed of each piece and direction)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","harvest-elsewhere")); from lib import *; import torch,time; from speed import SP,NB2
torch.cuda.set_per_process_memory_fraction(.17); torch.set_num_threads(1); D="cuda"; r=np.load(sys.argv[2]).astype(float); SR=44100; t0=time.time(); TT={0:[],1:[]}
for nm,(a,b) in ({"mid":(174.5,311),"early":(146,173),"late":(313,343)} if os.environ.get("PLAY") else {"mid":(174.5,311),"early":(10,170),"late":(350,470)}).items():
    x=r[int(a*SR):int(b*SR)]; x=resample(x-x.mean(),int((b-a)*8820)); x/=np.abs(x).max(); dur=b-a
    for low in (0,1):
        rate=2000 if low else 8000; tail=NF/rate
        for q in SP:
            if (q>1.2) if low else (q<.4): continue
            for t in np.arange(0,dur-2,30):
                n=min((60+tail)*q,dur-t)
                if n/q<15+tail or (n<(60+tail)*q*.6 and t>0): continue
                s=x[int(t*8820):int((t+n)*8820)]; y=resample(s,next_fast_len(int(len(s)/8820/q*rate))); G=feat(power(y.astype(np.float32),rate,bool(low)))
                if G is None or len(G)<50: continue
                G=G[:240]; u=(G*G).sum(1)
                if u.sum()**2/max((u*u).sum(),1e-9)/len(G)<.25: continue
                TT[low].append(("%s@%.0f"%(nm,t),len(s)/8820/(len(y)/rate),(G/np.sqrt((G*G).sum())).astype(np.float32)))
    print(nm,len(TT[0]),len(TT[1]),"%.0f s"%(time.time()-t0),file=sys.stderr,flush=True)
FT={l:[(g,torch.fft.rfft(torch.tensor(np.stack([np.pad(f,((0,NB2-len(f)),(0,0))) for _,_,t in g for f in (t,t[::-1])]),device=D),dim=1).conj().to("cpu")) for g in [TT[l][i:i+64] for i in range(0,len(TT[l]),64)]] for l in (0,1)}
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
for low,key in ((0,"mid"),(1,"low")):
    BB=[];ID=[]
    for rr in L:
        p=W+"f/%s.npz"%rr[0]
        if not os.path.exists(p): continue
        z=np.load(p)
        for c in range(int(z["use"])):
            G=feat(z[key][c]) if len(z[key][c])>=8 else None
            if G is None or not G.any(): continue
            for s in np.arange(0,max(1,len(G)-20),NB2-240): b=G[s:s+NB2]; BB.append(np.pad(b,((0,NB2-len(b)),(0,0)))); ID.append((rr[0],"LR"[c],s))
    best={}; print(key,len(BB),"blocks",file=sys.stderr,flush=True)
    for a in range(0,len(BB),64):
        B=torch.tensor(np.stack(BB[a:a+64]),device=D); X=torch.fft.rfft(B,dim=1); c2=torch.nn.functional.pad((B*B).sum(2).double(),(1,0)).cumsum(1)
        for g,A in FT[low]:
            s=torch.fft.irfft(torch.einsum("pfb,nfb->npf",A.to(D),X),NB2,dim=2)
            for j,(nm,v,t) in enumerate(g):
                l=len(t); e=c2[:,l:]-c2[:,:-l]; w=(np.sqrt(l/240)/e.clamp(min=.3*l*NB*.5).sqrt()).float(); q,k=(s[:,2*j:2*j+2,:e.shape[1]]*w[:,None]).max(2); q=q.cpu().numpy(); k=k.cpu().numpy()
                for n in range(len(q)):
                    i=ID[a+n]
                    for d in (0,1):
                        h=(i[0],i[1],nm,d)
                        if q[n,d]>best.get(h,(0,))[0]: best[h]=(float(q[n,d]),(i[2]+int(k[n,d]))/4,v)
        print(key,a,"%.0f s"%(time.time()-t0),file=sys.stderr,flush=True)
    for (i,c,nm,d),(v,p,q) in best.items(): print(i,c,key,nm,"fb"[d],"%.4f"%v,"%.2f"%p,"%.4f"%q,sep="\t")
