"""Exact starts and ends of the plays, from the video's own 44.1 kHz sound against the averages. python sameplay.py places.tsv > plays.tsv   Row: recording, series, start, end, first moment heard of the recording, last, score, start of the recording's own first sound is in the header."""
from lib import *; from scipy.signal import resample_poly
X=np.memmap(W+"h44.s16",np.int16,"r"); S=8820
def raw(a,n): i=int(round(a*44100)); return resample_poly(np.pad(np.asarray(X[max(0,i):i+n*5],float),(max(0,-i),0)),1,5)[:n],i/44100
def band(x,lo=150,hi=2400): F=rfft(x); f=np.arange(len(F))*S/len(x); F[(f<lo)|(f>hi)|(abs(f-625)<8)|(abs(f-1250)<8)|(abs(f-1875)<8)]=0; return irfft(F,len(x))
AV={k:recording(k) for k in ("long","early","late")}; BA={k:band(np.pad(v,(0,S*30))) for k,v in AV.items()}
for k,v in AV.items():
    e=np.sqrt(uniform_filter1d(v**2,S//50)); on=np.flatnonzero(e>.1*np.median(e[S*2:])); print("# %s: average runs from 0 to %.2f s, first sound over a tenth of the usual loudness at %.3f s, last at %.3f"%(k,len(v)/S,on[0]/S,on[-1]/S))
print("recording\tstart\tend\tfrom\tto\tscore\tlevel")
for l in open(sys.argv[1]):
    if l[0]=="#": continue
    k,st,p0,p1,nf,sc=l.rstrip("\n").split("\t"); st=float(st); p0,p1=float(p0),float(p1)
    if int(nf.split()[0])<1: continue
    m=(p0+p1)/2 if p1-p0<12 else p0+8; w=4; r,t=raw(st+m-w/2,w*S); r=band(r*np.hanning(len(r))); L=[]; b=BA[k]
    j=int((t-st)*S)
    c=[float(r@(b[j+d:j+d+len(r)])) if j+d>=0 else -1 for d in range(-60,61)]; d=int(np.argmax(c)); 
    dd=.5*(c[d-1]-c[d+1])/(c[d-1]-2*c[d]+c[d+1]) if 0<d<120 else 0; pos=(j+d-60+dd)/S; st2=t-pos          # average's zero in HARVEST time
    # follow in 0.2 s windows from 6 s before p0 to 12 s after p1
    a=max(p0-6,0) if p0>0 else -3; n=int((p1+12-a)*S); r,t=raw(st2+a,n); r=band(r); i0=int(round((t-st2)*S)); g=np.zeros(n); lo=max(0,-i0); q=b[max(0,i0):i0+n]; g[lo:lo+len(q)]=q[:n-lo]; h=int(.2*S); s=[]
    for i in range(0,n-h,h//2): u,v=r[i:i+h],g[i:i+h]; s.append((u@v)/np.sqrt((u@u)*(v@v)+1e-9))
    s=np.array(s); ts=a+(np.arange(len(s))*h/2+h/2)/S; ok=s>.35; run=np.convolve(ok,np.ones(5),"same")>=4; f=np.flatnonzero(run)
    if not len(f): continue
    print("%s\t%.4f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f"%(k,st2,st2+ts[f[-1]]+.1,ts[f[0]]-.1,ts[f[-1]]+.1,np.median(s[run]),np.sqrt((r**2).mean())))
