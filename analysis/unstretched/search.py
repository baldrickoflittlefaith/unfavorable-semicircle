"""search.py WORK LIST.tsv OUT [neo form0 ...]: the restored sounds against soundtracks, on the graphics card. numpy, scipy, torch, ffmpeg.
Wave test: 5 s pieces, 100 to 1,900 Hz, forwards and reversed, against each soundtrack as it is and clipped to two levels.
Shape test: 20 s pieces, loudness by semitone 10 times a second, 1/4 to 4 times as fast in 2% steps, pitch following the speed or kept, forwards and reversed.
OUT.tsv: one line per soundtrack, side and piece: best score forwards, best reversed, for each test, with place and speed."""
import sys,os,subprocess,threading,queue,time; H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(os.path.dirname(H)); sys.dont_write_bytecode=True
import numpy as np, torch; from scipy.signal import resample, resample_poly
torch.set_num_threads(1); D=torch.device('cuda'); torch.cuda.set_per_process_memory_fraction(.3); R=8000
T3='archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/'
CTRL=[('ROOT',T3+'♐ROOT.webm',[3000,9000,14000,20000]),('DELOCK','one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4',[30,65,100,135]),('NODE',T3+'♐NODE.mp4',[8220])]
def dec(f,t0,d): b=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-ss',str(t0),'-t',str(d),'-i',P+'/'+f,'-map','0:a:0','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(b,'<f4').copy()
def two(x): return torch.sign(x)*(x.abs()>1e-4)
def band(x):                                                         # 8 kHz -> 4 kHz, 100 to 1,900 Hz
    n=x.shape[-1]; X=torch.fft.rfft(x); f=torch.arange(X.shape[-1],device=D)*R/n; g=torch.sigmoid((f-100)/5)*torch.sigmoid((1900-f)/15); return torch.fft.irfft((X*g)[...,:n//4+1],n//2)/2
def unit(T): T=T-T.mean(-1,keepdim=True); return T/T.norm(dim=-1,keepdim=True)
def wave(FT,L,x):                                                    # x (c,n)
    n=x.shape[-1]; X=torch.fft.rfft(x); c2=torch.cumsum(torch.nn.functional.pad(x.double()**2,(1,0)),-1); e=c2[:,L:]-c2[:,:-L]; ok=e>L*3e-4**2; e=torch.sqrt(e.clamp(min=1e-12)).float(); V=[];I=[]
    for k in range(0,len(FT),16): r=torch.fft.irfft(X[None]*FT[k:k+16][:,None],n)[...,:n-L+1].abs()/e*ok; v,i=r.max(-1); V.append(v);I.append(i)
    return torch.cat(V),torch.cat(I)
NF=2048; HOP=800; ROW=61; _f=np.arange(NF+1)*R/(2*NF); _c=100*2**(np.arange(ROW)/12); FB=np.stack([np.clip(1-np.abs(12*np.log2(np.maximum(_f,1)/c)),0,None) for c in _c]); FB=torch.tensor((FB/FB.sum(1,keepdims=True)).astype('f4'),device=D); W0=torch.hann_window(NF,device=D)
def feat(x,hop=HOP):                                                 # (c,n) -> (c,61,frames): dB, floor 45 under the moment's peak, less the average of 18 semitones round it
    fr=torch.nn.functional.pad(x,(NF//2,NF//2)).unfold(-1,NF,hop); S=torch.cat([10*torch.log10(torch.fft.rfft(q*W0,2*NF).abs()**2@FB.T+1e-6) for q in fr.split(4096,1)],1).transpose(1,2)
    S=torch.maximum(S,S.amax(1,keepdim=True)-45); m=torch.nn.functional.avg_pool1d(S.transpose(1,2).reshape(-1,1,ROW),19,1,9,count_include_pad=False).reshape(S.shape[0],-1,ROW).transpose(1,2); return S-m
SP=1.02**np.arange(-70,71)
def templ(x):
    """20 s of sound -> for every speed and mode, features (61,L), unit length; q = how many times faster than the restored piece"""
    o=[]; F=feat(torch.tensor(x[None],device=D),80)[0].cpu().numpy()
    for q in SP:
        y=resample(x,int(round(len(x)/q))).astype('f4'); a=feat(torch.tensor(y[None],device=D))[0].cpu().numpy(); L=a.shape[1]; t=np.arange(L)*HOP/80*q; t=t[t<F.shape[1]-1]; i=t.astype(int); b=F[:,i]*(1-(t-i))+F[:,i+1]*(t-i); b=np.stack([b]) [0]
        for mode,z in (('tape',a),('kept',b)): z=z-z.mean(1,keepdims=True); o.append((q,mode,z/np.sqrt((z*z).sum()+1e-9)))
    return o
def main():
    W,lst,out=sys.argv[1:4]; want=sys.argv[4:]; pw=[]; ps=[]
    for n in want:
        a=np.load(f'{W}/{n}.npy'); 
        for s,y in enumerate(a):
            y=resample_poly(y,80,441).astype('f4'); tag=n+('' if len(a)==1 else '-LR'[0:1]+'LR'[s])
            for t in (np.arange(0,len(y)/R-5,2) if n=='neo' else np.arange(8,len(y)/R-10,30)): pw.append((f'{tag}@{t:.0f}',y[int(t*R):int((t+5)*R)]))
            if s==0:
                for t in ((0,10) if n=='neo' else np.linspace(20,len(y)/R-40,6)): ps.append((f'{tag}@{t:.0f}',y[int(t*R):int((t+20)*R)]))
    for n,f,ts in CTRL:
        for t in ts:
            y=dec(f,t,20 if n!='NODE' else 12); pw.append((f'control-{n}@{t}',y[8000:48000])); y2=y[8000:48000]; pw.append((f'control-clipped-{n}@{t}',np.clip(y2*30/(y2.std()+1e-9),-1,1).astype('f4')))
            if n!='NODE': ps.append((f'control-{n}@{t}',y))
    A=unit(band(torch.nn.functional.pad(torch.tensor(np.stack([w for _,w in pw]),device=D),(R,R)))[:,R//2:-R//2]); L=A.shape[-1]; TW=torch.cat([A,A.flip(-1)]); n8=1<<20; ov=5*R; n4=n8//2; FW=torch.conj(torch.fft.rfft(TW,n4)); K=len(pw)
    G=[templ(y) for _,y in ps]; KS=len(ps); M=8192; bank=[]
    for i in range(len(G[0])):
        L_=min(g[i][2].shape[1] for g in G); Z=np.stack([g[i][2][:,:L_] for g in G]); Z=np.concatenate([Z,Z[:,:,::-1]]); bank.append((G[0][i][0],G[0][i][1],L_,torch.tensor(Z.astype('f4'))))
    print(K,'wave pieces,',KS,'shape pieces,',len(bank),'speeds and modes',flush=True)
    lines=[l.rstrip('\n').split('\t') for l in open(lst)]; done={l.split('\t')[0] for l in open(out+'.tsv')} if os.path.exists(out+'.tsv') else set(); Q=queue.Queue(1)
    def reader():
        for l in lines:
            if l[0] in done: continue
            ch=min(2,int(l[2])); p=subprocess.Popen(['nice','ffmpeg','-nostdin','-v','error','-threads','1','-i',os.path.join(P,l[4]),'-map','0:a:0','-ar',str(R),'-ac',str(ch),'-f','s16le','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL); x=[]
            while True:
                b=p.stdout.read(1<<24)
                if not b: break
                x.append(np.frombuffer(b[:len(b)//2*2],'<i2'))
            p.wait(); x=np.concatenate(x) if x else np.zeros(0,'i2'); Q.put((l,x[:len(x)//ch*ch].reshape(-1,ch).T))
        Q.put(None)
    threading.Thread(target=reader,daemon=True).start(); o=open(out+'.tsv','a'); t0=time.time(); hrs=0; cnt=0
    while True:
        it=Q.get()
        if it is None: break
        l,x=it
        if x.shape[1]<R: o.write(l[0]+'\tempty\n'); continue
        if len(x)==2 and max(np.abs(x[0,a:a+(1<<22)].astype(int)-x[1,a:a+(1<<22)]).max() for a in range(0,x.shape[1],1<<22))<66: x=x[:1]
        C=len(x); BW=np.zeros((2,2*K,C,2)); BS=np.zeros((2,2*KS,C,3))   # wave: plain, clipped ; shape: tape, kept
        with torch.no_grad():
            for a in range(0,max(1,x.shape[1]-ov),n8-ov):
                z=x[:,a:a+n8].astype('f4')/32768; z=torch.tensor(np.pad(z,((0,0),(0,n8-z.shape[1]))),device=D)
                for m,y in enumerate((z,two(z)*.5)):
                    v,i=wave(FW,L,band(y)); v,i=v.cpu().numpy(),i.cpu().numpy(); u=v>BW[m,:,:,0]; BW[m,:,:,0][u]=v[u]; BW[m,:,:,1][u]=(a/R+i/4000)[u]
            F=torch.cat([feat(torch.tensor(x[:,a:a+(1<<24)].astype('f4')/32768,device=D)) for a in range(0,x.shape[1],1<<24)],2); mo=900
            for a in range(0,max(1,F.shape[2]-mo),M-mo):
                g=F[:,:,a:a+M]; 
                if g.shape[2]<M: g=torch.nn.functional.pad(g,(0,M-g.shape[2]))
                g=g-g.mean(2,keepdim=True); X=torch.fft.rfft(g); c1=torch.cumsum(torch.nn.functional.pad(g.double(),(1,0)),-1); c2=torch.cumsum(torch.nn.functional.pad(g.double()**2,(1,0)),-1); nn=min(M,F.shape[2]-a)
                for q,mode,L_,Z in bank:
                    L2=Z.shape[2]
                    if L2>nn: continue
                    e=((c2[...,L2:]-c2[...,:-L2])-(c1[...,L2:]-c1[...,:-L2])**2/L2).sum(1); ok=e>ROW*L2*1.0; ok[:,nn-L2+1:]=False; r=torch.fft.irfft(torch.einsum('kfw,cfw->kcw',torch.conj(torch.fft.rfft(Z.to(D),M)),X),M)[...,:M-L2+1]/torch.sqrt(e.clamp(min=1e-6)).float()*ok; v,i=r.max(-1); v,i=v.cpu().numpy(),i.cpu().numpy(); m=0 if mode=='tape' else 1; u=v>BS[m,:,:,0]; BS[m,:,:,0][u]=v[u]; BS[m,:,:,1][u]=((a+i)*HOP/R)[u]; BS[m,:,:,2][u]=q
        for c in range(C):
            for k,(t,_) in enumerate(pw): o.write('\t'.join([l[0],'LR'[c],'wave',t]+['%.3f\t%.2f\t%.3f'%(BW[m,k,c,0],BW[m,k,c,1],BW[m,K+k,c,0]) for m in (0,1)]+[l[4]])+'\n')
            for k,(t,_) in enumerate(ps): o.write('\t'.join([l[0],'LR'[c],'shape',t]+['%.3f\t%.1f\t%.3f\t%.3f\t%.3f'%(*BS[m,k,c],BS[m,KS+k,c,0],BS[m,KS+k,c,2]) for m in (0,1)]+[l[4]])+'\n')
        o.flush(); hrs+=float(l[1])/3600; cnt+=1
        if cnt%20==0 or hrs<20: print(cnt,l[4][-50:],'%.1f h in %.0f s'%(hrs,time.time()-t0),flush=True)
main()
