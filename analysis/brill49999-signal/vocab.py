from sym import *
import pickle
F=float(np.load(S+"F1.npy")); w=np.load(S+"w1.npy"); V=pickle.load(open(S+"vocab.pkl","rb")); V=[n for r in V[0].values() for n in r[4]]
V=[(s.decode("latin1") if isinstance(s,bytes) else s) for s in V if isinstance(s,(str,bytes))]; V=sorted({s for s in V if 8<=len(s)<=48 and s.isascii()}); print("names",len(V))
def stream(t0,t1): n=F+np.arange(int(t0*2400-F),int(t1*2400-F)); return np.c_[sfeat(n),np.ones(len(n))]@w,n/2400
from scipy.ndimage import percentile_filter,uniform_filter1d
rng=np.random.default_rng(0); byL={}
for s in V: byL.setdefault(len(s),[]).append(s)
def run(u,tm,label,sg=17.):
    lo=uniform_filter1d(percentile_filter(u,15,161),161); hi=uniform_filter1d(percentile_filter(u,85,161),161); u=(u-lo)/np.maximum(hi-lo,25)*108
    res=[]; shuf=[]
    for L,names in byL.items():
        A=np.array([np.frombuffer(s.encode(),"u1") for s in names]).astype(np.float32); n=len(u)-L-6
        G=np.lib.stride_tricks.sliding_window_view(u,L+5)[:n].astype(np.float32); H=G[:,4:4+L]; k=np.arange(45,123,3)[None,None]
        base=np.log(np.exp(-.5*((H[...,None]-k)/sg)**2).mean(-1)+1e-6).sum(1); frame=-.5*(((G[:,0]-L-1)/sg)**2+((G[:,1:4]/sg)**2).sum(1)+(G[:,-1]/sg)**2)+4.; ok=np.flatnonzero(frame>-6)
        for tag,B in (("r",A),("s",np.array([rng.permutation(r) for r in A]))):
            for i in range(0,len(B),20000):
                b=B[i:i+20000]; h=H[ok]; d=-.5*((h**2).sum(1)[:,None]-2*h@b.T+(b**2).sum(1)[None])/sg**2; sc=d-base[ok][:,None]+frame[ok][:,None]*.5; j=sc.argmax(1)
                for q in np.argsort(-sc[np.arange(len(ok)),j])[:8]: (res if tag=="r" else shuf).append((float(sc[q,j[q]]),float(tm[ok[q]]),names[i+j[q]]))
    res.sort(reverse=True); shuf.sort(reverse=True); print("==",label,"best shuffled",[round(a,1) for a,_,_ in shuf[:5]],"names above:",sum(a>shuf[0][0] for a,_,_ in res)); [print("  %.1f %.4f s %s"%r) for r in res[:12]]
u,t=stream(.5,2.37); run(u,t,"names, forwards"); run(u[::-1].copy(),t[::-1],"backwards"); u,t=stream(30,31.9); run(u,t,"30 s")
