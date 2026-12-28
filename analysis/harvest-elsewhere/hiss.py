"""B3. The long recording by itself: python hiss.py > hiss.txt"""
from lib import *; from scipy.signal import resample_poly; sys.path.insert(0,P+"analysis/stretching"); import marks
S=8820; z=np.load(os.environ["HM"]+"/avg_long.npz"); x=z["avg"].astype(float); n=z["n"]; x=x[:np.flatnonzero(n>0)[-1]+1]; rng=np.random.default_rng(6)
print("(a) repeats inside itself, 10 s pieces, 40 to 950 Hz"); y0=resample(x,int(len(x)/S*R)); y=irfft(flat(rfft(y0),len(y0)),len(y0)); y=env(y,.05*y.std()); m=next_fast_len(2*len(y)); Y=rfft(y,m); e=np.cumsum(np.r_[0.,y**2]); e=np.sqrt(e[NP:]-e[:-NP]); f=[];b=[]
for i in range(0,len(y)-NP,NP):
    s=y[i:i+NP]/np.linalg.norm(y[i:i+NP])
    for q,o in ((s,f),(s[::-1],b)): c=irfft(Y*rfft(q,m).conj(),m)[:len(e)]/e; c[max(0,i-R//2 if q is s else 0):(i+R//2 if q is s else 0)]=0; k=int(np.abs(c).argmax()); o.append((abs(c[k]),i/R,k/R))
print("   best forwards %.3f (piece at %.0f s, found at %.1f s), best backwards %.3f, %d pieces"%(*max(f),max(b)[0],len(f)))
# noise with the same average spectrum and the same slow changes of loudness at each pitch
def shaped(x):
    n=2048; w=np.hanning(n); h=n//2; st=np.arange(0,len(x)-n,h); X=rfft(np.lib.stride_tricks.sliding_window_view(x,n)[st]*w,axis=1); A=uniform_filter1d(np.abs(X)**2,69,axis=0)**.5; Z=rfft(np.lib.stride_tricks.sliding_window_view(rng.normal(size=len(x)),n)[st]*w,axis=1); Z*=A/np.sqrt((w**2).sum()); y=np.zeros(len(x)); v=irfft(Z,n,axis=1)
    for i,s in enumerate(st): y[s:s+n]+=v[i]
    return y
def cells(x):
    n=S//4; T=len(x)//n; X=np.abs(rfft(x[:T*n].reshape(T,n)*np.hanning(n),axis=1))**2; return X   # 0.25 s x 4 Hz
def noise(nm,x):
    X=cells(x); X=X[:, ::2]; X=X[4:-4]; Q=X/uniform_filter1d(X,33,axis=0); fr=np.arange(X.shape[1])*8.
    for lo,hi in ((60,300),(450,590),(660,800),(800,1100),(1300,1800),(1900,2400)):
        q=10*np.log10(Q[:,(fr>=lo)&(fr<hi)]+1e-9); g=q-q.mean(0); g=g/g.std(0); ac=[(g[d:]*g[:-d]).mean() for d in (1,2,4,8,16)]; bands=g.mean(1); nb=(g[:,1:]*g[:,:-1]).mean()
        print("   %-34s %4d-%4d Hz: spread %.2f dB; under -20 dB %.2f%%, over +7 dB %.3f%%; alike 0.25, 0.5, 1, 2, 4 s later %s; neighbouring pitches %.2f"%(nm,lo,hi,q.std(),100*(q<-20).mean(),100*(q>7).mean()," ".join("%+.3f"%a for a in ac),nb))
print("(c,d) spread of power in cells of 0.25 s x 4 Hz (every second pitch). Plain noise: 5.6 dB, 1%, 0.7%, 0")
one=np.memmap(W+"h44.s16",np.int16,"r"); a=int(20121*44100); single=resample_poly(np.asarray(one[a:a+44100*546],float),1,5)
for nm,s in (("averaged",x[:int(396*S)]),("averaged, last 150 s (2-4 plays)",x[int(396*S):int(548*S)]),("one play as it is in HARVEST",single),("noise shaped the same by us",shaped(x[:int(396*S)]))): noise(nm,s)
print("average spectrum, dB, by band: "+", ".join("%d Hz %.0f"%(f0,10*np.log10(np.abs(rfft(x[:S*390].reshape(-1,S)*np.hanning(S),axis=1)[:,int(f0*.94):int(f0*1.06)+1]**2).mean())) for f0 in (30,45,60,80,100,125,150,180,210,250,300,350,400,450,500,560,600,650,700,750,800,850,900,950,1000,1100,1250,1500,1750,2000,2250,2450,2700)))
print("loudness every 20 s, dB: "+" ".join("%.0f"%(20*np.log10(x[i:i+S*20].std())) for i in range(0,len(x)-S*20,S*20)))
print("(e) marks of a stretching program (analysis/stretching/marks.py: a line of 40 or more in NEO and FORM, under 10 otherwise)")
up=resample_poly(x[int(60*S):int(180*S)],5,1)
for nm,s in (("averaged, 60 to 180 s",up),("noise shaped the same by us",resample_poly(shaped(x[int(60*S):int(180*S)]),5,1))):
    c=marks.cutmark(s,secs=120); r=marks.blockmark(s,secs=120); print("   %s: cut pieces, line %.1f at %.0f samples, share copied whole %.3f; blocks "%(nm,c["z"],c["step"],c["good"])+" ".join("%d: %.1f"%q for q in r.items()))
