"""Step 1 B of CHECKS.txt: the same search at any speed. A speed of s means the clip, 44,100 samples a second, lasts s times as long in LOCK; block for block is 67.85.
  nice PY -I -B analysis/wobble/speeds.py W/LOCK.f32 LOW HIGH [planted speed] > analysis/wobble/speeds.txt
With a planted speed the clips are first laid into the right channel at that speed (no Opus), as a control."""
import sys, numpy as np, scipy.fft as sfft
sys.path[:0]=["analysis/wobble","analysis/lock-right"]; import match as M
from scipy.signal import firwin, resample_poly
from concurrent.futures import ThreadPoolExecutor
S=5; L=S*160; K=8; TOP=300
x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); lo,hi=map(float,sys.argv[2:4]); Q=[]
for k,(y,_,_) in M.sounds("forty").items():
    o=M.grid(y); on=np.flatnonzero(abs(y)>.01); a=o+max(0,on[0]-o)//160*160; f=y[a:a+(on[-1]+1-a)//160*160].reshape(-1,160); c=M.changed(f)
    good=[b for b in range(5,len(f)-S-5,S) if c[b+1:b+S].sum()>=2 and np.diff(f[b:b+S],axis=1).std()>.01]; pick=[good[i] for i in np.linspace(0,len(good)-1,K).astype(int)]
    Q+=[(k,b,f.ravel()) for b in pick]
    if len(sys.argv)>4:
        s=float(sys.argv[4])*48000/44100; u=resample_poly(f.ravel(),8,1); at=(20 if k=="f47ccf3f" else 800)*48000; n=min(len(x)-at,int(len(f.ravel())*s),700*48000); t=np.arange(n)/s; x[at:at+n]=np.interp(t,np.arange(len(u))/8,u)
C=np.concatenate([[0],np.cumsum(x)]); I=np.arange(len(C)); print(len(Q),"slices of 5 blocks:",[(k,b) for k,b,_ in Q],flush=True)
def one(s):
    P=s*48000/44100; r=48000/P; v=np.diff(np.interp(np.arange(0,len(x),P),I,C))/P; v[1:]-=np.exp(-2*np.pi*4.92/r)*v[:-1]; v[0]=0; n=len(v); m=sfft.next_fast_len(n+L,real=True)
    h=firwin(101,min(.98,TOP/(r/2))); v=np.convolve(v,h,"same"); Fv=sfft.rfft(v.astype("f4"),m); k=np.concatenate([[0],np.cumsum(v*v)]); e=np.sqrt(np.maximum(k[L:]-k[:-L],L*1e-6)); out=[]
    for j,(c,b,f) in enumerate(Q):
        q=np.convolve(np.diff(f,prepend=0),h,"same")[b*160:(b+S)*160]
        for back in (0,1):
            w=-q[::-1] if back else q; w=w-w.mean(); a=sfft.irfft(Fv*np.conj(sfft.rfft((w/np.sqrt((w*w).sum())).astype("f4"),m)),m)[:n-L+1]/e; i=int(abs(a).argmax())
            out.append((abs(float(a[i])),s,back,j,i*P/48000,(i+((b+S)*160 if back else -b*160))*P/48000))
    return out
sp=np.exp(np.arange(np.log(lo),np.log(hi),.001))
with ThreadPoolExecutor(2) as ex: R=[r for o in ex.map(one,sp) for r in o]
R.sort(reverse=True); print(len(sp),"speeds,",len(R),"searches. Best: likeness, speed, direction, clip and first block, second in LOCK, second at which the clip would start")
for l,s,b,j,t,u in R[:12]: print(f"  {l:.3f}  {s:7.2f}  {'backwards' if b else 'forwards '}  {Q[j][0]} {Q[j][1]:5d}  {t:8.2f}  {u:9.2f}")
g=[r for r in R if r[0]>=.7]; best=0
for l,s,b,j,t,u in g: best=max(best,len({q[3] for q in g if q[2]==b and Q[q[3]][0]==Q[j][0] and abs(q[1]/s-1)<.003 and abs(q[5]-u)<2+.003*5000*160*s/44100}))
print("searches at 0.7 or more:",len(g),"; most slices of one clip that agree on speed and place:",best,"(mark 3)")
