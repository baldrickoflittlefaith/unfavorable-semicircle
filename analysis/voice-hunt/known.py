"""known.py ITEMS.tsv TEMPLATE.npy SEGMENTS.json OUT.tsv [maxs] [mins]: where do the 36 known clips occur? GPU normalised correlation (90-1700 Hz), raw and whitened, every channel, speeds .5-20, both directions.
Prints peaks: raw > .6 or whitened > .3 and 1.25 x the runner-up character."""
import sys,json,subprocess,torch,numpy as np
D="cuda"; torch.backends.cuda.cufft_plan_cache[0].max_size=4; torch.cuda.set_per_process_memory_fraction(.25); AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; SR=4000; import os; SP=tuple(float(v) for v in os.environ.get("SPEEDS",".5,1,2,4,5,8,10,16,20").split(",")); N=1<<18
def rs(x,a,b):
    n=int(round(len(x)*b/a)); F=torch.fft.rfft(x); G=torch.zeros(n//2+1,dtype=F.dtype,device=x.device); k=min(len(F),len(G)); G[:k]=F[:k]; return torch.fft.irfft(G,n)*n/len(x)
t=torch.tensor(np.load(sys.argv[2]).astype(np.float32),device=D); f=torch.fft.rfftfreq(N,1/SR).to(D); B=((f>90)&(f<1700)).float(); TT=[]; LN=[]
for s in json.load(open(sys.argv[3])): a=max(0,int((s["start"]-.03)*16000)); b=int((s["start"]+max(s["length"],.3)+.05)*16000); c=rs(t[a:b],16000,SR); TT.append(c); LN.append(len(c))
TF=torch.stack([torch.fft.rfft(c,N) for c in TT]+[torch.fft.rfft(c.flip(0),N) for c in TT])*B; LN=torch.tensor(LN*2,device=D); M=int(LN.max())
def corr(a,w):
    A=torch.fft.rfft(a,N)*B
    if w: m=A.abs()**2; q=torch.nn.functional.avg_pool1d(m[None,None],2049,1,1024,count_include_pad=False)[0,0]; W=1/(q+1e-6*m.max()+1e-12).sqrt(); A=A*W; F=TF*W
    else: F=TF
    y=torch.fft.irfft(A,N); cs=torch.cat([torch.zeros(1,device=D,dtype=torch.float64),(y.double()**2).cumsum(0)]); c=torch.fft.irfft(A*F.conj(),N)[:,:N-M]; e=(F.abs()**2).sum(1)*2/N
    i=torch.arange(N-M,device=D)[None]+LN[:,None]; en=(cs[i]-cs[:N-M][None]).float()+cs[-1].float()/N*LN[:,None]*1e-3; return c.abs()/(en*e[:,None]).sqrt().clamp_min(1e-9)
o=open(sys.argv[4],"w"); o.write("id\tname\tch\tspeed\tdir\tmethod\ttime\tchar\tscore\trunner_up\n"); mx=float(sys.argv[5]) if len(sys.argv)>5 else 1e9; mn=float(sys.argv[6]) if len(sys.argv)>6 else 0; cnt=0
for l in open(sys.argv[1]):
    id_,sr,ch,dur,n,name,p=l.rstrip("\n").split("\t"); ch=int(ch)
    if not mn<=float(dur)<mx: continue
    q=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1"]+(["-f","s16le","-ar",sr,"-ac",str(ch)] if p.endswith(".s16") else [])+["-i",p,"-map","0:a:0","-ar","8000","-f","s16le","-"],capture_output=True).stdout
    torch.cuda.empty_cache(); x=np.frombuffer(q[:len(q)//(2*ch)*2*ch],np.int16).reshape(-1,ch); 
    if not len(x): continue
    same=ch==1 or np.abs(x[:,0].astype(int)-x[:,1]).max()<=2; cs=["mix"] if same else ["mix","left","right","diff"]; H=[]
    for sp in SP:
        R=SR/sp; blk=int((N-M)/R*8000)//160*160; keep=int(N/R*8000)//160*160
        for st in range(0,max(len(x)-int(.2*8000*sp),1),blk):
            z=torch.tensor(x[st:st+keep].astype(np.float32),device=D)
            for c in cs:
                a=z[:,0] if same or c=="left" else z[:,1] if c=="right" else z[:,0]+(z[:,1] if c=="mix" else -z[:,1])
                a=torch.nn.functional.pad(a,(0,(-len(a))%160)); a=rs(a-a.mean(),8000,R)[:N]
                if a.std()<.5: continue
                for w in (0,1):
                    C=corr(a,w); m,k=C.max(0); th=.3 if w else .6; cnt+=1
                    for _ in range(80):
                        i=int(m.argmax()); v=float(m[i])
                        if v<th: break
                        lo=max(0,i-700); j=int(k[i]); r=C[:,lo:i+700].max(1).values.clone(); r[j%36]=0; r[j%36+36]=0; ru=float(r.max()); m[lo:i+700]=0
                        if v>1.25*ru: H.append((c,sp,"rev" if j>=36 else "fwd",("raw","white")[w],st/8000+i/R,AL[j%36],v,ru))
    for h in H: o.write(f"{id_}\t{name}\t{h[0]}\t{h[1]:g}\t{h[2]}\t{h[3]}\t{h[4]:.2f}\t{h[5]}\t{h[6]:.3f}\t{h[7]:.3f}\n")
    o.flush()
print("done",cnt,"blocks")
