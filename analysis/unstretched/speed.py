"""speed.py WORK LIST.tsv OUT.tsv : the restored sounds at 1/4 to 4 times their speed (pitch follows) against soundtracks, by loudness of 40 semitones 4 times a second. Forwards and reversed. Graphics card."""
import sys,os,subprocess,time; H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(os.path.dirname(H)); sys.dont_write_bytecode=True
import numpy as np,torch; from scipy.signal import resample_poly,resample; from scipy.ndimage import uniform_filter1d; from scipy.fft import next_fast_len
torch.set_num_threads(1); torch.cuda.set_per_process_memory_fraction(.25); D=torch.device('cuda'); R=8000; NF=2048*2; HZ=4; NB=40
hz=250*2**(np.arange(NB+1)/12); fr=np.fft.rfftfreq(NF,1/R); lo=np.searchsorted(fr,hz[:-1]); hi=np.maximum(np.searchsorted(fr,hz[1:]),lo+1); w0=torch.hann_window(NF,device=D)
def feat(x):                                                          # as stage1.py of speed-matches: three looks per row
    hop=R/HZ/3; m=(int((len(x)-NF)/hop)+1)//3*3
    if m<24: return None
    i=torch.tensor((np.arange(m)*hop).astype(int)); x=torch.as_tensor(np.ascontiguousarray(x)); E=[]
    for a in range(0,m,3072): X=torch.fft.rfft(x[i[a:a+3072,None]+torch.arange(NF)].to(D).float()*w0).abs()**2; c=torch.nn.functional.pad(X.double().cumsum(1),(1,0)); E.append(((c[:,hi]-c[:,lo])/torch.tensor(hi-lo,device=D)).float().cpu())
    E=torch.cat(E).numpy().reshape(-1,3,NB).mean(1); Y=np.log(E+1e-7); w=13; on=(E.mean(1)>1e-4).astype(float); k=uniform_filter1d(on,w,mode='constant'); Y=(Y-uniform_filter1d(Y*on[:,None],w,axis=0,mode='constant')/np.maximum(k,1e-3)[:,None])*on[:,None]; Y-=Y.mean(1,keepdims=True); return np.clip(Y/(np.sqrt((Y*Y).sum(0)/max(on.sum(),1))+1e-2),-3,3).astype('f4')
def dec(f,ch,a=None,d=None): b=subprocess.run(['nice','ffmpeg','-nostdin','-v','error','-threads','1',*(['-ss',str(a),'-t',str(d)] if d else []),'-i',os.path.join(P,f),'-map','0:a:0','-ar',str(R),'-ac',str(ch),'-f','s16le','-'],capture_output=True).stdout; return np.frombuffer(b[:len(b)//(2*ch)*2*ch],'<i2').reshape(-1,ch).T
SP=np.exp(np.arange(-70,71)*.02); W,lst,out=sys.argv[1:4]; T=[]
Q=[('neo',W+'/neo.flac',[0])]+[(f'form{i}',f'{W}/form{i}.flac',list(range(5,800,130))) for i in range(3)]+[('control-DELOCK','one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4',[5,40,75,110]),('control-ROOT','archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐ROOT.webm',[3000,9000,14000,20000])]
for n,f,ts in Q:
    x=dec(f,1)[0].astype('f4')/32768
    for t in ts:
        for q in SP:
            s=x[int(t*R):int((t+60*q)*R)]; s=s[:next_fast_len(max(len(s)-2000,1))] if len(s)>8000 else s
            if len(s)<min(60*q,12)*R*.98: continue
            y=resample(s,next_fast_len(int(len(s)/q))) if q!=1 else s; F=feat(y.astype('f4'))
            if F is None or len(F)<30: continue
            u=(F*F).sum(1); 
            if u.sum()**2/max((u*u).sum(),1e-9)/len(F)<.25: continue
            T.append((f'{n}@{t}',q*len(s)/len(y)/q,torch.tensor(F/np.sqrt((F*F).sum()),device=D)))
    print(n,len(T),flush=True)
T.sort(key=lambda t:len(t[2])); BAT=[T[i:i+48] for i in range(0,len(T),48)]; done={l.split('\t')[0] for l in open(out)} if os.path.exists(out) else set(); o=open(out,'a'); t0=time.time(); cnt=0
for l in open(lst):
    k,du,ch,_,f=l.rstrip('\n').split('\t')
    if k in done or float(du)<15 or float(du)>9000 and 'ROOT' not in f and 'LOCUS 12' not in f: continue
    x=dec(f,min(2,int(ch)))
    if len(x)==2 and np.abs(x[0].astype(int)-x[1]).max()<66: x=x[:1]
    for c in range(len(x)):
        F=feat(x[c].astype('f4')/32768)
        if F is None: continue
        G=torch.tensor(F,device=D); N=next_fast_len(len(G)+400,True); X=torch.fft.rfft(G,N,dim=0); ce=torch.nn.functional.pad((G.double()**2).sum(1).cumsum(0),(1,0)); B={}
        for bt in BAT:
            bt=[t for t in bt if len(t[2])<=len(G)]
            if not bt: continue
            M=max(len(t[2]) for t in bt)
            for d in (0,1):
                A=torch.stack([torch.nn.functional.pad(t[2].flip(0) if d else t[2],(0,0,0,M-len(t[2]))) for t in bt]); r=torch.zeros(len(bt),N//2+1,dtype=torch.complex64,device=D)
                for j in range(0,len(bt),8): r[j:j+8]=(X[None]*torch.conj(torch.fft.rfft(A[j:j+8],N,dim=1))).sum(2)
                r=torch.fft.irfft(r,N,dim=1); V=[]
                for j,(tag,q,z) in enumerate(bt): L=len(z); e=ce[L:]-ce[:-L]; y=r[j,:len(G)-L+1]/torch.sqrt(e.clamp(min=1e-6)).float()*(e>.3*L*NB*.5)*(L/240)**.5; V.append(torch.stack(y.max(0)[:1]+(y.max(0)[1].float(),)))
                for (tag,q,z),(v,i) in zip(bt,torch.stack(V).cpu().tolist()):
                    if v>B.get((tag,d),(0,))[0]: B[(tag,d)]=(v,i/HZ,q)
        for (tag,d),v in B.items(): o.write('%s\t%s\t%s\t%s\t%.3f\t%.2f\t%.3f\t%s\n'%(k,'LR'[c],tag,'fb'[d],*v,f))
    o.flush(); cnt+=1
    if cnt%20==0: print(cnt,f[-40:],'%.0f s'%(time.time()-t0),flush=True)
print('done %.0f s'%(time.time()-t0))
