"""The marks. numpy, scipy."""
import numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.fft import rfft, irfft
from scipy.ndimage import median_filter
SR=44100
def frames(x,st,n): return np.lib.stride_tricks.sliding_window_view(x,n)[st]
def copies(x,H=128,w=512,lo=600,hi=9000,cut=400):
    """For each moment: how well the next w samples match the best place lo..hi later, that place, and loudness."""
    x=sosfiltfilt(butter(4,cut,'high',fs=SR,output='sos'),np.asarray(x,float)); st=np.arange(0,len(x)-w-hi-1,H); N=16384; C=np.zeros(len(st)); L=np.zeros(len(st),int); c2=np.concatenate([[0],np.cumsum(x*x)]); E=np.zeros(len(st))
    for k in np.array_split(np.arange(len(st)),max(1,len(st)//400)):
        A=frames(x,st[k],w); B=frames(x,st[k]+lo,hi-lo+w); r=irfft(np.conj(rfft(A,N,axis=1))*rfft(B,N,axis=1),N,axis=1)[:,:hi-lo]
        j=st[k][:,None]+lo+np.arange(hi-lo); e=c2[j+w]-c2[j]; a=(A*A).sum(1); q=r/np.sqrt(np.maximum(a[:,None]*e,1e-12)); q[e<.1*a[:,None]]=0; i=q.argmax(1); C[k]=q[np.arange(len(k)),i]; L[k]=i+lo; E[k]=a
    return st,C,L,E
def change(x,H=128,n=2048,gap=1024):
    """How unlike the spectra just before and just after each moment are."""
    x=np.asarray(x,float); w=np.hanning(n); st=np.arange(0,len(x)-n,H); M=[]
    for s in np.array_split(st,max(1,len(st)//2000)):
        m=np.log(np.abs(rfft(frames(x,s,n)*w,axis=1))[:,8:400]+1e-5).astype('f4'); M.append(m-m.mean(1)[:,None])
    M=np.concatenate(M); g=gap//H; a,b=M[:-g],M[g:]; c=(a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1)+1e-9); return st[:-g]+(n+gap)//2,1-c
def grid(v,H,lo=900,hi=24000,ok=None):
    """Even grid in a series: best step in samples, and how far its line stands above its neighbours (first 3 overtones added)."""
    v=np.asarray(v,float); k=int(hi/H)|1; 
    if ok is not None: v=np.where(ok,v,np.median(v[ok]) if ok.any() else 0)
    v=v-np.convolve(np.pad(v,k//2,'edge'),np.ones(k)/k,'valid'); s=v.std()+1e-12; v=np.clip(v/s,-4,4)*np.hanning(len(v)); N=4*2**int(np.ceil(np.log2(len(v)))); P=np.abs(rfft(v,N))**2; b=4*max(8,int(40)); P=P/(median_filter(P,2*b+1)/np.log(2)+1e-9)
    f=np.arange(int(N*H/hi),int(N*H/lo)); S=np.zeros(len(f)); best=0
    for h in (1,2,3,4):
        q=np.minimum((f*h)[:,None]+np.arange(-(h//2),h//2+1),len(P)-1); S=S+P[q].max(1); z=(S-h*1.5)/np.sqrt(h); 
        i=int(z.argmax()); 
        if z[i]>best: best=z[i]; per=N*H/f[i]
    return per,best
def edge(x):
    """Where the sound stops: frequency under which 99.9% of the energy lies, and steepest drop over 1/12 octave in the average spectrum, dB, with its place."""
    x=np.asarray(x,float); n=8192; st=np.arange(0,len(x)-n,n); P=(np.abs(rfft(frames(x,st,n)*np.hanning(n),axis=1))**2).mean(0); f=np.arange(len(P))*SR/n; c=np.cumsum(P)/P.sum(); f999=f[np.searchsorted(c,.999)]
    g=np.geomspace(60,15000,96); d=10*np.log10(np.array([P[(f>=q/1.09)&(f<q)].mean() if ((f>=q/1.09)&(f<q)).any() else np.nan for q in g])+1e-14)-10*np.log10(np.array([P[(f>=q*1.03)&(f<q*1.12)].mean() if ((f>=q*1.03)&(f<q*1.12)).any() else np.nan for q in g])+1e-14); i=int(np.nanargmax(d)); up=P[f>g[i]*1.1].sum()/P.sum(); return f999,d[i],g[i],10*np.log10(up+1e-14)
def whiten(x,lo=300,hi=9000):
    """Flatten the average spectrum (third-octave steps too coarse for single notes: smoothed over 40 Hz) between lo and hi, so held notes don't look like copies."""
    x=np.asarray(x,float); n=8192; st=np.arange(0,len(x)-n,n); w=np.hanning(n); X=rfft(frames(x,st,n)*w,axis=1); P=np.convolve((np.abs(X)**2).mean(0),np.ones(7)/7,'same'); f=np.arange(len(P))*SR/n; top=P.max(); G=1/np.sqrt(P+1e-6*top); G[(f<lo)|(f>hi)]=0
    h=np.roll(irfft(G,n),n//2)*np.hanning(n); from scipy.signal import oaconvolve; return oaconvolve(x,h,'same')
def cutmark(x,H=128,secs=60):
    """Mark C. Step of the joins, height of its line, share of moments copied whole, typical lag, slowing = step/(step-lag)."""
    y=whiten(x[:int(secs*SR)]); st,C,L,E=copies(y,H); ok=E>1e-3*np.percentile(E,90); per,z=grid(C,H,900,9000,ok); good=ok&(C>.9); near=good&(L>.3*per)&(L<per*1.02); lag=np.median(L[near]) if near.any() else np.nan
    return dict(step=per,z=z,med=np.median(C[ok]),good=good.sum()/max(1,ok.sum()),lag=lag,slow=per/(per-np.mean(L[near])) if near.any() and per>np.mean(L[near]) else np.nan)
def blockmark(x,secs=60):
    """Mark R. For each block step 1024..16384: how far the line at exactly that step stands above its neighbours in the 'change' series."""
    x=x[:int(secs*SR)]; o={}
    for h in (1024,2048,4096,8192,16384):
        H=h//32; st,v=change(x,H,2*h,h//2); v=np.clip((v-np.median(v))/(1.48*np.median(np.abs(v-np.median(v)))+1e-9),-4,4)*np.hanning(len(v)); N=len(v)//32*32; P=np.abs(rfft(v[:N]))**2; k=N//32; w=max(6,k//8); b=np.r_[P[k-w:k-3],P[k+4:k+w+1]]; o[h]=P[k-1:k+2].max()/(b.mean()+1e-12)
    return o
def drawmark(x):
    """Mark P, crude: steady distance between corners (a second difference that jumps every p samples), the same all through (2nd lowest of up to 12 parts)."""
    x=np.asarray(x,float); n=1<<17; m=min(12,max(1,len(x)//(n//2)-1)); best=None
    for d in (1,2):
        S=[]
        for i in range(m):
            a=int(i*(len(x)-n)/max(1,m-1)); q=np.abs(np.diff(x[a:a+n],d)); q=np.pad(q,(0,n-len(q))); q=q/(np.convolve(q,np.ones(2001)/2001,'same')+1e-7*np.abs(x).max()+1e-12); P=np.abs(rfft((q-q.mean())*np.hanning(n)))**2; P/=median_filter(P,501)+1e-12*P.max(); S.append(np.maximum(np.maximum(P,np.roll(P,1)),np.roll(P,-1)))
        s=np.sort(S,0)[min(2,len(S)-1)]; lo=int(n/200); s=s[lo:]; i=int(s.argmax())+lo
        if best is None or s.max()>best[1]: best=(n/i,s.max(),d)
    return best
def share(x,p,d):
    """How much of the wave's corners (order d) fall within 3 of every p samples, for 1, 2 and 3 times p; blocks of 4096, middle value. Returns the best multiple, its share, and what an even spread would give."""
    out=[]
    for k in (1,2,3):
        P=p*k; v=[]
        if P<4: continue
        for a in np.linspace(0,len(x)-5000,60).astype(int):
            q=np.diff(x[a:a+4096+d],d)**2
            if q.sum()<1e-9: continue
            h=np.bincount((np.arange(4096)%P).astype(int),q); v.append((h+np.roll(h,1)+np.roll(h,2)).max()/q.sum())
        if v: out.append((np.median(v)*P/3,P,np.median(v)))
    top=max(out)[0] if out else 0; return next((P,v) for q,P,v in out if q>=.85*top) if out else (p,0.)
def st_ms(step): m=(step+352)*1000/SR; r=round(m); return r if abs(int(SR*r/1000)-352-step)<=2 and 73<=r<=125 else None
def name(c,b,e,p,s):
    """The rule. Returns method and settings."""
    r=st_ms(c['step'])
    if r and c['z']>=40:
        ok=r in(125,90); t=1/c['slow'] if c['slow']==c['slow'] else 9
        if not ok: ok=abs(.5+(125-r)/50-t)<.08 or abs(.5+(90-r)/33.33-t)<.08
        if ok: return 'C',f"SoundTouch pieces {r} ms, step {c['step']:.0f}, slowed {c['slow']:.1f}"
    if c['good']>=.6: return 'C?',"copied pieces, program unknown"
    if p[1]>=8000 or p[1]>=1000 and s[1]>=min(.5,1.8*3/s[0]): return 'P',f"{'straight lines' if p[2]==2 else 'stairs'}, slowed {p[0] if p[0]<4 and abs(s[0]-2*p[0])<.01 else s[0]:.2f}"
    if e[3]<=-65 and e[1]>=25 and e[2]<=10000: return 'P',f"empty above {e[2]:.0f} Hz"
    h=max((2048,4096,8192,16384),key=b.get)
    if b[h]>=60 and c['good']<=.2: return 'R',f"block step {h}"
    return '-','no mark'
def allmarks(x):
    c=cutmark(x); b=blockmark(x); e=edge(x); p=drawmark(x); return c,b,e,p,share(x,p[0],p[2])
def line(c,b,e,p,s): return f"C step {c['step']:7.1f} z{c['z']:7.1f} med {c['med']:.2f} good {c['good']:.2f} lag {c['lag']:5.0f} x{c['slow']:5.2f} | R "+' '.join(f'{v:6.1f}' for v in b.values())+f" | P top {e[0]:5.0f} drop {e[1]:4.0f}@{e[2]:5.0f} above {e[3]:4.0f} corners {p[0]:7.3f} z{p[1]:7.0f} d{p[2]} share {s[1]:.2f} of {s[0]:.2f} || {' '.join(name(c,b,e,p,s))}"
