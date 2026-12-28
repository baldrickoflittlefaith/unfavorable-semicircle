"""1q: joins DEPTH's 100 pieces in order (from piece 59, after the handshake's end in 37) and looks for repeats.  Use: python3 -B depth_join.py CIRCLE.npy OUTFOLDER > depth_join.txt"""
import sys,subprocess,wave,numpy as np; from scipy.signal import fftconvolve,resample_poly; q=np.load(sys.argv[1]).astype(int); at=q[:100]; o=np.argsort(at); f=int(np.flatnonzero(o==58)[0]); o=np.r_[o[f:],o[:f]]; R=44100
def snd(k): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f"analysis/depth/sounds/{k+1:03d}.flac","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
def edges(x):                                              # a piece starts after the silence within its first 0.2 s and lasts 2.252 s
    n=R//200; e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); z=np.flatnonzero(e[:36]<.0012); a=(z[-1]+1)*n if len(z) else 0; return a,min(len(x),a+int(2.252*R))
S={k:snd(k) for k in range(100)}; E={k:edges(S[k]) for k in S}; print("length with sound (s): middle %.3f, least %.3f, most %.3f; starts at (s) %.3f to %.3f"%(*np.percentile([(b-a)/R for a,b in E.values()],[50,0,100]),min(a for a,b in E.values())/R,max(a for a,b in E.values())/R))
step=int(round(2.302*R)); J=np.zeros(step*100+R,np.float32)
for i,k in enumerate(o): a,b=E[k]; b=min(b,a+step); J[i*step:i*step+b-a]=S[k][a:b]
from scipy.signal import butter,sosfiltfilt
d=resample_poly(J,1,6); r=R/6; h=sosfiltfilt(butter(4,[250,3000],'band',fs=r,output='sos'),d)
def rep(x,name):
    n=int(r); hits=[]; c2=np.cumsum(np.r_[0,x.astype(float)**2])
    for i in range(0,len(x)-n,n):
        s=x[i:i+n]; c=fftconvolve(x,s[::-1],"valid")/np.sqrt(np.maximum((c2[n:]-c2[:-n])*(s*s).sum(),1e-6)); c[max(0,i-n//2):i+n//2]=0; j=int(np.abs(c).argmax()); hits.append((float(c[j]),i/r,(j-i)/r))
    v=np.array([abs(h[0]) for h in hits]); print(name,"best likeness of a second with any other place: middle %.2f, 95%% %.2f, highest %.2f"%(np.median(v),np.quantile(v,.95),v.max()),"; five highest (likeness, at, shift s)",[(round(h[0],2),round(h[1],1),round(h[2],3)) for h in sorted(hits,key=lambda h:-abs(h[0]))[:5]])
rep(h,"wave, 250 to 3,000:"); env=np.sqrt(np.convolve(d**2,np.ones(int(.05*r))/int(.05*r),"same"))[::73]; ev=env-env.mean(); rr=r/73; ac=fftconvolve(ev,ev[::-1])[len(ev)-1:]/(ev**2).sum()/np.linspace(1,1e-3,len(ev))
k=np.arange(len(ac))/rr; m=(k>.5)&(k<150); t=np.argsort(-np.where(m,ac,0))[:8]; print("loudness curve, best shifts (s):",[(round(float(k[i]),2),round(float(ac[i]),2)) for i in t],"| exact multiples of a piece?",[round(float(k[i]/2.302),2) for i in t])
g=np.random.default_rng(0); mx=[]
for _ in range(20): p=g.permutation(100); e2=np.concatenate([ev[int(i*2.302*rr):int((i+1)*2.302*rr)] for i in p]); a=fftconvolve(e2,e2[::-1])[len(e2)-1:]/(e2**2).sum()/np.linspace(1,1e-3,len(e2)); kk=np.arange(len(a))/rr; mx.append(a[(kk>.5)&(kk<150)].max())
print("   the same with pieces in random order: highest %.2f to %.2f"%(min(mx),max(mx)))
T=1.63; t=np.arange(len(ev))/rr
for lo,hi in ((0,46),(46,92),(92,138),(138,184),(184,230)): u=[(abs((ev[(t>=lo)&(t<hi)]*np.exp(-2j*np.pi*t[(t>=lo)&(t<hi)]/p)).sum())/np.sqrt((ev[(t>=lo)&(t<hi)]**2).sum()*len(ev)/10),p) for p in np.arange(1.2,2.6,.005)]; print("   beat in seconds %d to %d: strongest at %.3f s (%.2f)"%(lo,hi,max(u)[1],max(u)[0]))
print("order used:",[int(k)+1 for k in o])
with wave.open(sys.argv[2]+"/depth-in-order.wav","wb") as w: w.setparams((1,2,R,0,"NONE","")); w.writeframes((np.clip(J/np.abs(J).max()*.9,-1,1)*32767).astype("<i2").tobytes())
