import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sym import *; import est
f=int(np.load(S+"first.npy"))-5.25; x0=np.load(S+"src.npy").astype(float); rng=np.random.default_rng(11); r0,rn=160,280; sr=44100
def analyse(x):
    est.x=x; w,s=fit(f,rn,r0); v=read(w,f,200,200); q=np.percentile(v[:,28],[2.5,97.5]); g=(q[1]-q[0])/243; o=(v[:,28]-q[0])/g+6; z=(v[:,24]-np.percentile(v[:,24],2.5))/g
    e=np.exp(-2j*np.pi*z[:-1]/256); d=np.exp(2j*np.pi*np.diff(o)/256); m=(d*e).mean(); c=[abs((d*rng.permutation(e)).mean()) for _ in range(300)]; raw=np.exp(2j*np.pi*(np.diff(v[:,28])-v[:-1,24])/256).mean()
    return s,abs(m),(abs(m)-np.mean(c))/np.std(c),np.angle(m)*128/np.pi,np.angle(raw)*128/np.pi,v
s,R,ex,ce,cr,v=analyse(x0); print("real: rms %.1f R %.3f excess %.1f centre %+.0f raw %+.0f"%(s,R,ex,ce,cr))
# response: the wave of the real table explained by its own read bytes (known ones set to their true value)
w,_=fit(f,rn,r0); V=read(w,f,rn,r0)
for k,c in KN.items(): V[:,k]=c
V=np.clip(V,0,255); n0=f+68*r0; i0=int((n0+30)/2400*sr); i1=int((n0+68*rn-30)/2400*sr); t=np.arange(i0,i1); q=t/sr*2400-n0
L=np.arange(-6,7.01,.25)   # held pulse as a sum of narrow steps
def design(b): 
    c=np.floor(q[:,None]-L[None]).astype(int); return b[np.clip(c,0,len(b)-1)]
X=design(V.ravel()); X1=np.c_[X,np.ones(len(X))]; h=np.linalg.solve(X1.T@X1+np.diag([len(X)*30.]*X.shape[1]+[0.]),X1.T@x0[t]); res=x0[t]-X1@h; print("share of the wave explained by the bytes read %.2f"%(1-res.var()/x0[t].var()))
def vorbis(y):
    o=subprocess.run("ffmpeg -v error -f f32le -ar 44100 -ac 2 -i - -c:a libvorbis -b:a 112k -f ogg - | ffmpeg -v error -i - -f f32le -ac 1 -",shell=True,input=np.c_[y,y].astype("<f4").tobytes(),capture_output=True).stdout; o=np.frombuffer(o,"<f4").astype(float); return np.r_[o,np.zeros(len(y))][:len(y)]
def made(broken):
    b=np.zeros((rn,68),"u1"); cl=-rng.integers(1,200,rn); sz=rng.integers(20,1500,rn); of=40000+np.r_[0,np.cumsum(sz)[:-1]]; sz2=rng.permutation(sz) if broken else sz
    for i in range(rn):
        for p,val in ((0,cl[i]),(8,rng.integers(0,120)),(12,rng.integers(0,300)),(16,rng.integers(0,90)),(24,sz2[i]),(28,of[i])): b[i,p:p+4]=np.frombuffer(int(val).to_bytes(4,"little",signed=True),"u1")
    y=x0.copy(); y[t]=np.c_[design(b.ravel().astype(float)),np.ones(len(t))]@h+np.roll(res[::-1],int(rng.integers(0,len(res)))); a,e=i0-sr,i1+sr; y[a:e]=vorbis(y[a:e]); return y
for br in (False,True):
    o=np.array([analyse(made(br))[:5] for _ in range(20)]); print("made by us,","rule broken" if br else "rule obeyed",": rms %.1f; R %.3f (%.3f to %.3f); excess %.1f (%.1f to %.1f); centre %+.0f (%+.0f to %+.0f); raw centre %+.0f (%+.0f to %+.0f)"%(o[:,0].mean(),o[:,1].mean(),o[:,1].min(),o[:,1].max(),o[:,2].mean(),o[:,2].min(),o[:,2].max(),*[g for j in (3,4) for g in (np.median(o[:,j]),o[:,j].min(),o[:,j].max())]),flush=True)
