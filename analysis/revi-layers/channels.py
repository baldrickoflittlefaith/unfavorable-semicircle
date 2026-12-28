"""Step 3, the stereo copy. python -B channels.py WORK (revi.f32, yt_0.f32, yt_1.f32)"""
import sys,numpy as np; W=sys.argv[1]+"/"; SR=44100; x,L,R=(np.fromfile(W+n+".f32","f4") for n in ("revi","yt_0","yt_1"))
M=(L+R)/2; from scipy.signal import correlate
def lag(a,b): c=correlate(a[:20*SR],b[:20*SR],"full","fft"); return int(np.abs(c).argmax())-20*SR+1
def fine(a,b,at,n=SR*2,U=16):
    p=a[at:at+n]; q=b[at:at+n]; F=np.fft.rfft(p)*np.conj(np.fft.rfft(q)); c=np.fft.irfft(F,n*U); k=int(c.argmax()); return (k if k<n*U/2 else k-n*U)/U
o=lag(x,M); print("mono file = stereo copy moved by %d samples"%o); a=x[o:] if o>0 else x; b0=0 if o>0 else -o; n=min(len(a),len(L)-b0); a=a[:n]; L,R,M=(v[b0:b0+n] for v in (L,R,M)); print("  what is left of the distance at 2, 12, 22, 34 s, in samples:"," ".join("%.3f"%fine(a,M,int(t*SR)) for t in (2,12,22,34)))
for nm,v in (("mean",M),("left",L),("right",R),("half difference",(L-R)/2),("mean, laid 1,000 wrong",np.roll(M,1000))):
    c=[np.corrcoef(a[i:i+SR],v[i:i+SR])[0,1] for i in range(0,n-SR,SR) if a[i:i+SR].std()>.1]; print("  likeness of the mono file with the %s: middle %.4f, lowest %.4f, over 0.95 in %d of %d pieces of 1 s"%(nm,np.median(c),min(c),sum(q>.95 for q in c),len(c)))
c=[np.corrcoef(L[i:i+SR],R[i:i+SR])[0,1] for i in range(0,n-SR,SR) if L[i:i+SR].std()>.1]; print("  likeness of left with right: middle %.3f, from %.3f to %.3f"%(np.median(c),min(c),max(c))); g=M[np.abs(M)>.8]@a[np.abs(M)>.8]/(M[np.abs(M)>.8]@M[np.abs(M)>.8]); print("  mono file = mean x %.4f"%g)
def far(s,k=5): j=np.nonzero(np.diff(s.astype(int)))[0]; q=np.ones(len(s),bool); [q.__setitem__(slice(max(0,v-k),v+k+1),False) for v in j]; return q
sm=np.where(a>.8,1,np.where(a<-.8,-1,np.where(np.abs(a)<.25,0,9))); st=np.where(a>.5,1,np.where(a<-.5,-1,0))
for off in (0,1000,-1000):
    l,r=np.roll(L,off)>0,np.roll(R,off)>0; m=far(st)&far(l)&far(r)&(sm!=9)&(np.abs(np.roll(L,off))>.3)&(np.abs(np.roll(R,off))>.3); e=l.astype(int)+r-1
    print("  laid %+d: contradictions %.3f%% of %d samples (at the top %.3f%%, middle %.3f%%, bottom %.3f%%)"%(off,100*np.mean(e[m]!=sm[m]),m.sum(),*[100*np.mean(e[m&(sm==h)]!=h) for h in (1,0,-1)]))
np.stack([a,L,R]).astype("f4").tofile(W+"aligned.f32")
