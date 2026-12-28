"""Step 3c: a passage against every soundtrack by loudness of 40 pitches 4 times a second, passage played 1/8 to 8 times as long in steps of 2%.
LOOPS=workfolder HE=workfolder of analysis/harvest-elsewhere python -B loudness.py PASSAGE.f32(44.1 kHz) LIST OUT.tsv     LIST: ID, seconds, ... file. SPEEDS=8,32 for other limits. Row: soundtrack, side, range, piece start s, backwards, score, place s, slowed by"""
import os,sys,time,numpy as np; H=os.path.dirname(os.path.abspath(__file__))+"/../harvest-elsewhere"; sys.path.append(H); import importlib.util
sp=importlib.util.spec_from_file_location("helib",H+"/lib.py"); L=importlib.util.module_from_spec(sp); sp.loader.exec_module(L); from lib import G,torch,W; from scipy.signal import resample; from scipy.fft import next_fast_len; T0=time.time(); NB2=2048
F0=os.environ["HE"]+"/f/"; m=np.fromfile(sys.argv[1],"f4"); dur=len(m)/44100; TT={0:[],1:[]}; X0=np.fft.rfft(m)
A,B=map(float,os.environ.get('SPEEDS','0.125,8').split(','))
for q in np.exp(np.arange(round(np.log(A)/.02),round(np.log(B)/.02)+1)*.02):
    for low in (0,1):
        rate=2000 if low else 8000; n=next_fast_len(int(dur*q*rate)); h=n//2+1; Y=np.zeros(h,"c8"); a=min(h,len(X0)); Y[:a]=X0[:a]; y=torch.fft.irfft(torch.tensor(Y,device=G),n).cpu().numpy()*(n/len(m)); F=L.feat(L.power(y.astype("f4"),rate,bool(low)))
        if F is None: continue
        ln=min(240,len(F))
        if ln<60: continue
        for s in range(0,len(F)-ln+1,max(1,int(30*q*4))):
            f=F[s:s+ln]; u=(f*f).sum(1)
            if u.sum()**2/max((u*u).sum(),1e-9)/ln<.25: continue
            TT[low].append((s/4/q,len(y)/rate/dur,(f/np.sqrt((f*f).sum())).astype("f4")))
print("pieces",len(TT[0]),len(TT[1]),"%.0f s"%(time.time()-T0),flush=True); CT={}
for low in (0,1):
    CT[low]=[]
    for g in range(0,len(TT[low]),64): t=TT[low][g:g+64]; A=np.stack([np.pad(f,((0,NB2-len(f)),(0,0))) for _,_,f in t]+[np.pad(f[::-1],((0,NB2-len(f)),(0,0))) for _,_,f in t]); CT[low].append((t,torch.fft.rfft(torch.tensor(A,device=G),dim=1).conj()))
o=open(sys.argv[3],"w")
for l in open(sys.argv[2]):
    r=l.rstrip("\n").split("\t"); p=F0+r[0]+".npz"
    if not os.path.exists(p): print("no features",r[0]); continue
    z=np.load(p); top=[]
    for low,key in ((0,"mid"),(1,"low")):
        for c in range(int(z["use"])):
            F=L.feat(z[key][c]) if len(z[key][c])>=60 else None
            if F is None or not F.any(): continue
            best={}; st=np.arange(0,max(1,len(F)-59),NB2-240)
            for b in range(0,len(st),16):
                B=np.stack([np.pad(F[s:s+NB2],((0,NB2-len(F[s:s+NB2])),(0,0))) for s in st[b:b+16]]); FX=torch.fft.rfft(torch.tensor(B,device=G),dim=1); e=torch.nn.functional.pad(torch.tensor((B*B).sum(2),device=G).double().cumsum(1),(1,0))
                for t,FA in CT[low]:
                    s=torch.fft.irfft(torch.einsum("pfk,bfk->pbf",FA,FX),NB2,dim=2)
                    for ln in sorted({len(x[2]) for x in t}):
                        i=[a for a,x in enumerate(t) if len(x[2])==ln]; ii=torch.tensor(i+[a+len(t) for a in i],device=G); M=NB2-ln+1; w=(np.sqrt(ln/240)/(e[:,ln:]-e[:,:-ln]).clamp(min=.3*ln*40*.5).sqrt()).float(); v,k=(s[ii,:,:M]*w[None]).reshape(len(ii),-1).max(1); v=v.cpu().numpy(); k=k.cpu().numpy()
                        for a in range(len(ii)):
                            x=t[i[a%len(i)]]; kk=(round(x[0]/3)*3,round(np.log(x[1])/.02),int(a>=len(i)))
                            if v[a]>best.get(kk,(0,))[0]: best[kk]=(float(v[a]),(st[b+k[a]//M]+k[a]%M)/4,x[1],x[0])
            bp={}
            for (pc,qi,bk),v in best.items(): bp.setdefault((pc,bk),[]).append(v)
            for (pc,bk),v in bp.items():
                for u in sorted(v,reverse=True)[:3]: o.write("%s\t%s\t%s\t%.2f\t%d\t%.4f\t%.2f\t%.4f\n"%(r[0],"LR"[c],key,u[3],bk,u[0],u[1],u[2])); top.append((u[0],key,"LR"[c],"fb"[bk],round(u[2],3),u[3],u[1]))
    top.sort(reverse=True); print("%.0f"%(time.time()-T0),r[0],r[4].split("/")[-1][:28],top[:2],flush=True)
