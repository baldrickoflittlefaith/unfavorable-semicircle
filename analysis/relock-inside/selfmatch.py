"""Does the restored sound return within itself, or in another sound at the same speed?  python -B selfmatch.py WORK [other sound, side]"""
import sys,numpy as np
from edges import load
from scipy.signal import resample_poly
from scipy import fft as sf
W=sys.argv[1]; SR=4900; y=np.fromfile(W+"/restored.f32","<f4").reshape(-1,2)
def prep(x):
    x=resample_poly(x,1,9).astype("f8"); n=len(x); F=np.fft.rfft(x,1<<int(np.ceil(np.log2(n)))); N=2*(len(F)-1); f=np.arange(len(F))*SR/N; A=np.abs(F)**2; b=int(20/(SR/N)); c=np.cumsum(np.r_[0,A]); i=np.arange(len(F)); a=np.maximum(i-b,0); e=np.minimum(i+b,len(F)); F/=np.sqrt((c[e]-c[a])/(e-a))+1e-9; F*=(f>60)&(f<1350); return np.fft.irfft(F)[:n].astype("f4")
T=[("restored",c,prep(y[:,c])) for c in (0,1)]; TT=T if len(sys.argv)<3 else [(sys.argv[2].split("/")[-1][:12],c,prep(load(sys.argv[2])[:,c])) for c in (0,1)]
for nm,c,t in TT:
    n=len(t); L=SR; N=1<<int(np.ceil(np.log2(n+L))); FT=np.fft.rfft(t,N).astype("c8"); e=np.cumsum(np.r_[0,t.astype(float)**2]); en=np.sqrt(np.maximum(e[L:]-e[:-L],1e-3*e[-1]*L/n)).astype("f4")
    for _,d,q in T:
        if d!=c: continue
        o=[]
        for a in range(0,len(q)-L,4*SR):
            p=q[a:a+L]; p=p-p.mean(); s=np.linalg.norm(p)
            if s<1e-6: continue
            r=[]
            for z in (p,p[::-1]):
                v=sf.irfft(FT*np.conj(sf.rfft((z/s).astype("f4"),N)),N)[:len(en)]/en
                if len(sys.argv)<3 and c==d: v[max(0,a-SR):a+SR]=0
                j=np.abs(v).argmax(); r+=[float(v[j]),j/SR]
            o.append((a/SR,*r))
        o=np.array(o); np.save(W+"/self-%s-%d-%d.npy"%(nm,d,c),o); g=np.abs(o[:,1])>=.5; print("pieces of side",d,"over",nm,"side",c,": n",len(o),"at 0.5 or more:",g.sum(),"; best",np.abs(o[:,1]).max().round(3),"backwards best",np.abs(o[:,3]).max().round(3),flush=True)
        for w in o[g][:400:6]: print("   %.0f s -> %.3f s (distance %.4f) %.2f"%(w[0],w[2],w[2]-w[0],w[1]))
