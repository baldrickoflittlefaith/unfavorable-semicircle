import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sym import *; import est
a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]; f=int(np.load(S+"first.npy"))-5.25; N=int(151*sr); i=np.floor(1191.28791*sr)-np.arange(N); rng=np.random.default_rng(5)
for nm,x in (("joined",np.load(S+"src.npy").astype(float)),("forward",np.array(a[:N],float)),("backward",np.array(a[np.clip(i.astype(int),0,len(a)-1)],float))):
    est.x=x; w,s=fit(f,280,160); v=read(w,f,200,200); q=np.percentile(v[:,28],[2.5,97.5]); g=(q[1]-q[0])/243; o=(v[:,28]-q[0])/g+6; z=(v[:,24]-np.percentile(v[:,24],2.5))/g
    d=np.exp(2j*np.pi*(np.diff(o)-z[:-1])/256); m=d.mean(); c=[abs((np.exp(2j*np.pi*np.diff(o)/256)*np.exp(-2j*np.pi*rng.permutation(z[:-1])/256)).mean()) for _ in range(1000)]
    raw=np.exp(2j*np.pi*(np.diff(v[:,28])-v[:-1,24])/256).mean(); D=np.angle(d)*128/np.pi
    print(nm,"scale %.2f; R %.3f (raw %.3f), excess %.1f sd, shuffled highest of 1000 %.3f; centre %+.0f (raw %+.0f); within 32 of 0: %d of %d, chance %.0f"%(g,abs(m),abs(raw),(abs(m)-np.mean(c))/np.std(c),max(c),np.angle(m)*128/np.pi,np.angle(raw)*128/np.pi,(abs(D)<=32).sum(),len(D),len(D)/4))
    if nm=="joined": np.save(S+"D.npy",D)
