"""reuse.py ITEMS.tsv PIECES.tsv OUT.tsv [names,regex] [speeds]: are pieces of one soundtrack reused in another? PIECES: label id ch start seconds. 8 kHz, 90-3600 Hz, whitened normalised correlation on the GPU, forwards and backwards.
Writes every peak > .12 whose score is > 1.0x the block's other peaks x 1.3 (raw score, z against that block's own correlations)"""
import sys,subprocess,torch,numpy as np,re
D="cuda"; torch.cuda.set_per_process_memory_fraction(.45); SR=8000; import os; N=1<<int(os.environ.get("LOGN","19"))
I={}; [I.setdefault(l.split("\t")[0],l.rstrip("\n").split("\t")) for l in open(sys.argv[1])]
rx=re.compile(sys.argv[4]) if len(sys.argv)>4 else None; SP=[float(v) for v in sys.argv[5].split(",")] if len(sys.argv)>5 else [1.]
def dec(it,ss=None,t=None,rate=8000):
    _,sr,ch,*_,p=it; ch=int(ch); q=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1"]+(["-f","s16le","-ar",sr,"-ac",str(ch)] if p.endswith(".s16") else [])+(["-ss",str(ss)] if ss is not None else [])+["-i",p]+(["-t",str(t)] if t else [])+["-map","0:a:0","-ar",str(rate),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(q[:len(q)//(2*ch)*2*ch],np.int16).reshape(-1,ch)
def pick(z,c): return z[:,0] if z.shape[1]==1 or c=="left" else z[:,1] if c=="right" else z[:,0]+(z[:,1] if c=="mix" else -z[:,1])
f=torch.fft.rfftfreq(N,1/SR).to(D); B=((f>90)&(f<3600)).float()
def wh(A,n=2049): m=A.abs()**2; q=torch.nn.functional.avg_pool1d(m.reshape(-1,1,m.shape[-1]),n,1,n//2,count_include_pad=False).reshape(m.shape); return A/(q+1e-5*m.amax(-1,keepdim=True)+1e-12).sqrt()*B
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; T=[torch.tensor(pick(dec(I[i],s,n).astype(np.float32),c),device=D) for _,i,c,s,n in L]; LN=torch.tensor([len(t) for t in T]*2,device=D); M=int(LN.max())
F=wh(torch.stack([torch.fft.rfft(t-t.mean(),N) for t in T]+[torch.fft.rfft((t-t.mean()).flip(0),N) for t in T])); e=(F.abs()**2).sum(1)*2/N; o=open(sys.argv[3],"w"); o.write("label\tpiece_id\tpiece_start\tin_id\tin_name\tch\tspeed\tdir\ttime\tscore\tz\n"); nb=0
for id_,it in I.items():
    if rx and not rx.search(it[5]): continue
    for sp in SP:
        x=dec(it,rate=int(SR/sp)); ch=x.shape[1]
        if not len(x): continue
        cs=["mix"] if ch==1 or np.abs(x[::7,0].astype(int)-x[::7,1]).max()<=2 else ["left","right","diff"]
        for st in range(0,max(len(x)-SR//4,1),N-M):
            z=x[st:st+N].astype(np.float32)
            for c in cs:
                a=torch.tensor(pick(z,c),device=D); 
                if a.std()<.5: continue
                A=wh(torch.fft.rfft(a-a.mean(),N)); y=torch.fft.irfft(A,N); C=torch.fft.irfft(A[None]*F.conj(),N)[:,:N-M]; q=torch.cat([torch.zeros(1,device=D,dtype=torch.float64),(y.double()**2).cumsum(0)]); i=torch.arange(N-M,device=D)[None]+LN[:,None]; en=(q[i]-q[:N-M][None]).float()+q[-1].float()/N*LN[:,None]*.05
                R=C.abs()/(en*e[:,None]).sqrt().clamp_min(1e-9); sd=R[:,:max(len(z),1)].pow(2).mean(1).sqrt(); nb+=len(R); v,k=R.max(1)
                for _ in range(3):
                    for j in torch.nonzero((v>.12)&(v>8*sd))[:,0].tolist():
                        l=L[j%len(L)]; o.write(f"{l[0]}\t{l[1]}\t{l[3]}\t{id_}\t{it[5]}\t{c}\t{sp:g}\t{'rev' if j>=len(L) else 'fwd'}\t{(st+int(k[j]))/SR*1:.2f}\t{float(v[j]):.3f}\t{float(v[j]/sd[j]):.1f}\n")
                        R[j,max(0,int(k[j])-2000):int(k[j])+2000]=0
                    v,k=R.max(1)
    o.flush()
print("done; piece x block comparisons:",nb)
