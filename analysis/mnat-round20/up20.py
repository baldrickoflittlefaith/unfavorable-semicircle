"""up20.py WORK STEP : is UPRIGHT's sound taken from DELOCK, REDLOC or RELOCK? Marks 3 in CHECKS.txt. STEP: known | real | luck | plants"""
import sys,csv,subprocess,numpy as np,time
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d
R=22050; HOP=1102; N=8192; Q=48; LO,OCT=70.,5.5; nb=int(OCT*Q); fb=LO*2**(np.arange(nb)/Q); PAD=96
P='../../'
def feat(x):
    w=np.hanning(N); n=(len(x)-N)//HOP; f=np.fft.rfftfreq(N,1/R); X=np.empty((n,nb),np.float32)
    for i in range(n): X[i]=np.interp(fb,f,np.abs(np.fft.rfft(x[i*HOP:i*HOP+N]*w)))
    X=np.log(X+1e-3*np.median(X)+1e-9); X-=gaussian_filter1d(X,Q/2,axis=1); X=np.clip(X,-1,4); X-=X.mean(0); return X/(X.std()+1e-9)
SP=1.04**np.arange(-53,54)       # length of the template against UPRIGHT's own: 1/8 to 8
def search(T,G,speeds=SP,mxp=PAD,keep=False):
    """T template, G target (frames x bins). best (z, length factor, pitch in half tones, place s, direction)"""
    out=[]; g=np.pad(G,((0,0),(PAD,PAD)))
    for sp in speeds:
        m=int(round(len(T)*sp))
        if m<20 or m>len(G)*.9: continue
        t=np.stack([np.interp(np.linspace(0,len(T)-1,m),np.arange(len(T)),c) for c in (gaussian_filter1d(T,.5/sp,axis=0) if sp<1 else T).T],1); t=t-t.mean(0)
        L=len(G)+m; L=2**int(np.ceil(np.log2(L))); FG=np.fft.rfft(g,L,axis=0).astype(np.complex64); E=np.cumsum(np.vstack([np.zeros((1,g.shape[1])),g**2]),0); E=E[m:]-E[:-m]; Ec=np.cumsum(np.hstack([np.zeros((len(E),1)),E]),1)
        for d in(1,-1):
            FT=np.conj(np.fft.rfft(t[::d],L,axis=0)).astype(np.complex64); nt=np.sqrt((t**2).sum()); S=[]
            for p in range(PAD-mxp,PAD+mxp+1,1):
                c=np.fft.irfft((FG[:,p:p+nb]*FT).sum(1),L)[:len(E)]; S.append(c/(nt*np.sqrt(Ec[:,p+nb]-Ec[:,p])+1e-6))
            S=np.array(S); z=S/S.std(); k=np.unravel_index(z.argmax(),z.shape); out.append((float(z[k]),float(sp),(k[0]-mxp)/4,k[1]*HOP/R,d,float(S[k])))
    out.sort(reverse=True); return out
say=lambda n,o:print('%-26s'%n,' | '.join('%.2f x%.3f %+.2f %.1fs %s r%.2f'%(a[0],a[1],a[2],a[3],'fwd' if a[4]>0 else 'back',a[5]) for a in o[:3]),flush=True)
def wav(n): _,x=wavfile.read(f'{W}/{n}.wav'); return x.mean(1).astype(float) if x.ndim>1 else x.astype(float)
def dec(f,ss,t):
    x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-t',str(t),'-i',P+f,'-map','0:a:0','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,'<f4').reshape(-1,2); return x.mean(1).astype(float)
def others(n=12):
    rows=[l.rstrip('\n').split('\t') for l in open(P+'analysis/sound-files/items.tsv')]; rows=[r for r in rows if len(r)>6 and r[6].startswith(('one-offs/','archive-org/')) and 150<float(r[3])<400 and not any(k in r[6] for k in('DELOCK','REDLOC','RELOCK','UPRIGHT'))]
    seen={}; [seen.setdefault(r[0],r) for r in rows]; rows=list(seen.values()); rng=np.random.default_rng(3); return [rows[i] for i in rng.permutation(len(rows))[:n]]
if __name__=='__main__':
    W,step=sys.argv[1:3]; t0=time.time(); D=feat(wav('DELOCK'))
    if step=='known':
        x=wav('REDLOC'); 
        for s in(20,100,200):
            say(f'REDLOC {s}-{s+12} s in DELOCK',search(feat(x[s*R:(s+12)*R]),D)); print(round(time.time()-t0),'s')
    U=wav('UPRIGHT')
    if step=='real':
        u=feat(U); h=len(u)//2; re=wav('REDLOC'); rl=wav('RELOCK'); T={'DELOCK':[D],'REDLOC':[feat(re)],'RELOCK':[feat(rl[i:i+200*R]) for i in range(0,len(rl)-100*R,200*R)]}
        for n,gs in T.items():
            for nm,t in(('whole',u),('first half',u[:h]),('second half',u[h:])):
                o=[]
                for j,g in enumerate(gs): o+=[(a[0],a[1],a[2],a[3]+j*200,a[4],a[5]) for a in search(t,g)[:3]]
                o.sort(reverse=True); say(f'{nm} in {n}',o)
    if step=='luck':
        u=feat(U)
        for r in others(6): say('UPRIGHT in '+r[5][:14],search(u,feat(dec(r[6],0,200))))
        rng=np.random.default_rng(4)
        for i in range(6): k=rng.permutation(12); say(f'cut and shuffled {i}',search(feat(np.concatenate([U[a*R:(a+1)*R] for a in k])),D))
    if step=='plants':
        rng=np.random.default_rng(5); d=wav('DELOCK'); line=float(sys.argv[3]); n=0; from scipy.signal import butter,sosfilt
        rum=sosfilt(butter(4,45,fs=R,output='sos'),U); hits={}
        for i in range(12):
            sp=2**rng.uniform(-2.5,2.5); pi=rng.uniform(-12,12); a=rng.uniform(5,150-12/sp if sp<1 else 150); piece=d[int(a*R):int((a+12/sp)*R)]
            wavfile.write(W+'/p.wav',R,(piece/np.abs(piece).max()*.7).astype('f4')); subprocess.run(['rubberband','-q','-t',str(sp),'-p',str(pi),W+'/p.wav',W+'/q.wav'],check=True,stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL); _,y=wavfile.read(W+'/q.wav'); y=y[:12*R].astype(float); m=min(len(y),len(rum)); y=y[:m]/y.std()*rum.std()+rum[:m]; y=np.clip(y,-np.abs(U).max()*.6,np.abs(U).max()*.6)
            o=search(feat(y),D)[0]; ok=o[0]>line and abs(o[3]-a)<1.5 and abs(o[2]+pi)<1; n+=ok; print('%.2f slowed %.2f pitch %+.1f at %.1f -> %.2f at %.1f %+.2f %s'%(o[0],sp,pi,a,o[1],o[3],o[2],'found' if ok else '-'),flush=True)
        print('found',n,'of 12, line',line)
