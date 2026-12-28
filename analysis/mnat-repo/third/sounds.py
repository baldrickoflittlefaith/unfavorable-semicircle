"""B, C, D, G, H, I, K2 of CHECKS.txt: sounds. Use: python3 -I sounds.py PROJECT FOLDER(with form0.npy to form2.npy, FORM with the stretching undone, from analysis/unstretched) PARTS"""
import sys,subprocess,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30)); P,W=sys.argv[1:3]; do=sys.argv[3]
A=P+"/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
def load(f,ss=0,t=None,ch=None,sr=44100):
    af=["-af",ch] if ch else []; n=2 if ch is None else 1
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",f,"-vn","-map","0:a:0","-ac",str(n),"-ar",str(sr),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4"); return a.reshape(-1,n)
def acf(x,m):
    x=x-x.mean(); n=1<<int(np.ceil(np.log2(len(x)+m))); r=np.fft.irfft(np.abs(np.fft.rfft(x,n))**2)[:m]; e=np.cumsum(x*x); k=np.arange(m); return r/np.sqrt(e[len(x)-1-k]*(e[-1]-np.r_[0,e][k])+1e-9)
if "B" in do:
    print("B. FORM 2, rows of 2,048"); S=44100
    for lab,x,lo,hi in (("as posted",load(A+"FORM series/♐FORM 2.mp4",0,200)[:,0],0,196),("restored",np.load(W+"/form2.npy")[0],0,196)):
        hit=[]
        for t in range(lo,hi,4):
            r=acf(x[t*S:(t+4)*S],2601); q=r[1500:]; b=1500+q.argmax(); far=np.r_[r[1500:2040],r[2057:]].max(); hit.append((t,round(float(r[2048]),2),int(b),round(float(r[2048]-far),2)))
        print("  ",lab,"windows (second, likeness at 2,048, best distance, lead) where 2,048 is best:",[h for h in hit if h[2]==2048])
        print("     from 36 to 68 s:",[h for h in hit if 36<=h[0]<68])
if "C" in do:
    print("C. FORM restored: mirror of the spectrum at a spacing. Correlation of the complex spectrum with itself moved by the spacing, 4 s pieces, mean of |c|, in units of the scatter of 400 other spacings")
    rng=np.random.default_rng(2); oth=rng.uniform(3000,15000,400)
    for i in range(3):
        x=np.load(f"{W}/form{i}.npy")[0].astype(float); n=1<<17; c={}; names={f"44100/{k}":44100/k for k in (3,4,5,6,7,8,9,10,11,12,13,14)}
        allv=np.r_[list(names.values()),oth]; tot=np.zeros(len(allv)); m=0
        for a in range(0,len(x)-n,n*2):
            s=x[a:a+n]; 
            if s.std()<1e-4: continue
            X=np.fft.fft(s*np.hanning(n)); 
            for j,f in enumerate(allv):
                k=int(round(f*n/44100)); tot[j]+=abs(np.vdot(X,np.roll(X,-k)))/np.vdot(X,X).real
            m+=1
        tot/=m; b=tot[len(names):]; print(f"   FORM {i}:",sorted([(round(float((tot[j]-b.mean())/b.std()),1),nm,round(allv[j],1)) for j,nm in enumerate(names)])[::-1]," highest of 400 others %.1f"%((b.max()-b.mean())/b.std()))
if "D" in do:
    print("D. COEF"); x=load(A+"♐COEF.mp4")[:,0].astype(float); n=4096; h=1024; w=np.hanning(n)
    def peaks(a,b,lo=1600,hi=3200):
        out=[]
        for t in range(int(a*44100),int(b*44100)-n,h):
            s=np.log(np.abs(np.fft.rfft(x[t:t+n]*w,4*n))+1e-9); l,u=int(lo*4*n/44100),int(hi*4*n/44100); k=l+s[l:u].argmax()
            if l<k<u-1: d=(s[k-1]-s[k+1])/2/(s[k-1]-2*s[k]+s[k+1]); out.append((k+d)*44100/4/n)
        return np.array(out)
    def fit(f): L=np.log2(f/1000); N=np.arange(5,61); R=np.array([abs(np.exp(2j*np.pi*N0*L).mean()) for N0 in N]); o=R.argsort()[::-1]; return [(int(N[i]),round(float(R[i]),3)) for i in o[:6]],"25:",round(float(R[20]),3),"rank",int((R>R[20]).sum()+1),"offset at 25 from 1000 Hz (steps)",round(float(np.angle(np.exp(2j*np.pi*25*L).mean())/2/np.pi),3)
    for a,b in ((217,228),(228,240),(217,240),(0,60),(60,120),(120,180),(180,217),(240,252),(0,252)): f=peaks(a,b); print("  ",a,"to",b,"s,",len(f),"moments:",*fit(f))
    f=peaks(217,240); hst,ed=np.histogram(1200*np.log2(f/1000),bins=np.arange(800,2020,12)); print("   217 to 240 s, commonest tones (cents above 1000 Hz, Hz, count):",[(int(ed[i]+6),round(1000*2**((ed[i]+6)/1200)),int(hst[i])) for i in hst.argsort()[::-1][:20]])
if "G" in do:
    print("G. GEN"); f=A+"♐GEN.mp4"
    for a,b in ((60,120),(1000,1060),(2000,2060),(2072,2079),(2195,2285)):
        x=load(f,a,b-a).mean(1).astype(float); n=44100; r=[];p=[]
        for i in range(len(x)//n): s=np.abs(np.fft.rfft(x[i*n:(i+1)*n]*np.hanning(n)))**2; k=100+s[100:4000].argmax(); r.append(s[max(k-20,100):k+21].sum()/s[100:4000].sum()); p.append(int(k))
        print(f"   {a} to {b} s: level {10*np.log10((x*x).mean()+1e-20):.1f} dB, highest value {np.abs(x).max():.4f}; share of 100 to 4,000 Hz in the strongest 40 Hz: median {np.median(r):.2f}; strongest tone each second {p[:25]}")
if "H" in do:
    print("H. NODE's melody"); x=load(A+"♐NODE.mp4",8218.8,12.4,ch="anull")[:,0].astype(float); n=4410; seq=[]
    N=1<<17; w=np.hanning(n); f=np.arange(N//2+1)*44100/N
    for i in range(0,len(x)-n,1102):
        s=np.abs(np.fft.rfft(x[i:i+n]*w,N)); lv=np.sqrt((x[i:i+n]**2).mean()); u=(f>190)&(f<900); k=np.nonzero(u)[0][0]+s[u].argmax(); seq.append((i/44100,f[k],lv))
    seq=np.array(seq); on=seq[:,2]>.02; m=69+12*np.log2(seq[:,1]/430.3); q=np.round(m).astype(int); notes=[]; i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i] and on[j]: j+=1
        if on[i] and j-i>=4: notes.append((round(float(seq[i,0]),2),int(q[i]),j-i,round(float(np.median(m[i:j]-q[i])),2)))
        i=max(j,i+1)
    nm="C C# D D# E F F# G G# A A# B".split(); print("   notes of 0.1 s or more:",len(notes),[(t,nm[a%12]+str(a//12-1),round(l*.025,2),c) for t,a,l,c in notes]); long=[a for t,a,l,c in notes if l>=6]
    for lab,L in (("0.1 s",[a for _,a,_,_ in notes]),("0.15 s",long)):
        z=[(sum((a-k)%12 in (0,2,4,5,7,9,11) for a in L),nm[k]) for k in range(12)]; print("   at least",lab,":",len(L),"notes; in one major scale, best three",sorted(z)[::-1][:3])
if "I" in do:
    print("I. PORT"); x=load(A+"♐PORT.mp4"); S=44100; L=len(x)/S; print("   sound %.2f s"%L)
    mono=x.mean(1); T=int(3863*S); 
    # the sixth playing: find its start with 20 s of the passage from 100 s
    a=mono[100*S:120*S]; seg=mono[3900*S:4100*S]; n=1<<24; r=np.fft.irfft(np.fft.rfft(seg,n)*np.conj(np.fft.rfft(a,n)))[:len(seg)-len(a)]; lag=3900*S+int(r.argmax())-100*S; print("   sixth playing starts at %.4f s"%(lag/S))
    y=mono[lag:]; b=mono[:len(y)]; m=min(len(y),len(b))//S; c=[(y[i*S:(i+1)*S]@b[i*S:(i+1)*S])/np.sqrt((y[i*S:(i+1)*S]**2).sum()*(b[i*S:(i+1)*S]**2).sum()+1e-12) for i in range(m)]; print("   likeness second by second, last 30 s:",np.round(c[-30:],2),"| before that, middle %.3f"%np.median(c[:-30]))
    lr=x[:int(715.35*S)].astype(np.float32); half=len(lr)//2
    for top in (22050,6000):
     print(f"   left against right, whitened, 300 to {top} Hz")
     for lab,z in (("whole",lr),("first half",lr[:half]),("second half",lr[half:])):
         n=1<<17; acc=np.zeros(n//2+1,complex); 
         for i in range(0,len(z)-n//2,n//2): s=z[i:i+n//2]; X=np.fft.rfft(s[:,0]*np.hanning(n//2),n);Y=np.fft.rfft(s[:,1]*np.hanning(n//2),n);acc+=X*np.conj(Y)
         fq=np.arange(n//2+1)*44100/n; u=(fq>300)&(fq<top); g=np.fft.irfft(np.where(u,acc/np.abs(acc).clip(1e-12),0)); d=np.r_[-np.arange(200,11026),np.arange(200,11026)]; v=g[d]; o=v.argsort()[:4]; near=(np.abs(d)>=3029)&(np.abs(d)<=3036); print("  ",lab,"lowest distances",[(int(d[i]),round(float((v[i]-v.mean())/v.std()),1)) for i in o],"| best within 3,029 to 3,036: %.1f"%((v[near].min()-v.mean())/v.std()))
if "K" in do:
    print("K2. NEO, left minus right"); x=load(A+"♐NEO.mp4",0,460); s,d=x.sum(1),x[:,0]-x[:,1]; q=lambda z,a,b:10*np.log10((z[int(a*44100):int(b*44100)]**2).mean()+1e-20); print("   level of left+right %.1f dB, of left-right %.1f dB; likeness of left and right %.3f"%(q(s,0,449),q(d,0,449),np.corrcoef(x[:449*44100].T)[0,1]))
    e=lambda z:np.sqrt((z[:449*44100].reshape(-1,441)**2).mean(1))
    for lab,z in (("left-right",d),("left+right",s)): r=acf(e(z).astype(float),600); o=[k for k in range(20,599) if r[k]==r[max(k-8,0):k+9].max()]; o=sorted(o,key=lambda k:-r[k])[:6]; print("   beat of",lab,"(seconds, likeness):",[(k/100,round(float(r[k]),2)) for k in o])
