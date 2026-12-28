#!/usr/bin/env python3
"""Is SQEN a song at some speed? python3 -I song_match.py QUERY SONGS_DIR SONGS.tsv OUT.tsv [SPEEDMAX] [extra file ...]
Query: whole track. Two fingerprints at 20 frames/s: (a) spectrum: change of level in 20 third-octave bands 60-5000 Hz; (b) beat: change of total level. Songs are resampled in the fingerprint domain:
a song played s times faster has its bands read at f/s and its time axis squeezed by s. Speeds 1/M..M in 0.5 % steps, forwards and backwards. The query is cut in 12 s pieces hopped 6 s; every place in the song is tried.
Score of a song = best mean of piece correlations with all pieces in step (whole), and best single piece. OUT: one line per song."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,os,glob,numpy as np,subprocess; sys.path.insert(0,PROJECT + "/analysis/signals"); from spec import load
R=22050; FR=20
def spect(x,step):
    N=2048; w=np.hanning(N); n=max(1,int((len(x)-N)/step)); return np.array([np.abs(np.fft.rfft(x[int(i*step):int(i*step)+N]*w))**2 for i in range(n)],np.float32)
C=60*2**(np.arange(20)/3.13); f=np.fft.rfftfreq(2048,1/R)
def bands(cum,s):   # power between band edges read at f/s
    e0=np.searchsorted(f,C/2**.16/s); e1=np.maximum(np.searchsorted(f,C*2**.16/s),e0+1); ok=e1<len(f); e0=np.minimum(e0,len(f)-1);e1=np.minimum(e1,len(f)); B=cum[:,e1]-cum[:,e0]; B[:,~ok]=0; return B
def feat(B):        # log level, minus 1 s running mean, clipped
    L=np.log10(B+1e-7*B.mean()+1e-12); T=np.log10(B.sum(1,keepdims=True)+1e-9); L=np.hstack([L,np.repeat(T,1,1)]); k=FR; c=np.vstack([np.zeros((1,L.shape[1])),np.cumsum(L,0)]); n=len(L); a=np.maximum(np.arange(n)-k//2,0); b=np.minimum(np.arange(n)+k//2+1,n)
    D=L-(c[b]-c[a])/(b-a)[:,None]; return np.clip(D,-1,1).astype(np.float32)
def query(p):
    x=load(p,0,600,R)[:,0]; P=spect(x,R/FR); cum=np.hstack([np.zeros((len(P),1)),np.cumsum(P.astype(float),1)]); return feat(bands(cum,1.))
def ncc(Q,X,rev):  # per-lag normalised correlation of 12 s pieces; all lags
    L=12*FR; n=len(X); N=1<<int(np.ceil(np.log2(n+L))); Y=X[::-1] if rev else X; F=np.fft.rfft(Y,N,axis=0); e=np.vstack([np.zeros((1,Y.shape[1])),np.cumsum(Y.astype(float)**2,0)]); E=np.sqrt(np.maximum(e[L:]-e[:-L],1e-3)); o=[]
    for a in range(0,len(Q)-L+1,L//2):
        q=Q[a:a+L]; r=np.fft.irfft(F*np.conj(np.fft.rfft(q,N,axis=0)),N,axis=0)[:n-L+1]/E/np.sqrt((q**2).sum(0)+1e-3); o.append((a,r[:,:-1].mean(1),r[:,-1]))
    return o
def match(Q,p,M):
    x=load(p,0,900,R)[:,0]; P0=spect(x,R/FR/2.); cum=np.hstack([np.zeros((len(P0),1)),np.cumsum(P0.astype(float),1)]); res={"whole":(-1,),"piece":(-1,),"beat":(-1,)}; cnt=0
    for s in np.exp(np.arange(-np.log(M),np.log(M)+.0025,.005)):
        t=np.arange(0,len(P0)-1,2*s); i=t.astype(int)
        if s>1.5:  # average the frames that fall together
            c=np.vstack([np.zeros((1,20)),np.cumsum(bands(cum,s),0)]); j=np.minimum((t+2*s).astype(int),len(P0)); B=(c[j]-c[i])/(j-i)[:,None]
        else: B=bands(cum,s)[i]
        if len(B)<13*FR: continue
        X=feat(B)
        for rev in(0,1):
            o=ncc(Q,X,rev); n=len(o[0][1]); cnt+=len(o)*n; tot=np.zeros(n); k=np.zeros(n)
            for a,r,b in o:
                m=int(r.argmax()); res["piece"]=max(res["piece"],(float(r[m]),round(s,3),rev,m/FR-a/FR,a/FR)); m=int(b.argmax()); res["beat"]=max(res["beat"],(float(b[m]),round(s,3),rev,m/FR-a/FR,a/FR)); d=n-a
                if d>0: tot[:d]+=r[a:]; k[:d]+=1
            g=np.where(k>=min(4,len(o)),tot/np.maximum(k,1),-1); m=int(g.argmax()); res["whole"]=max(res["whole"],(float(g[m]),round(s,3),rev,m/FR))
    return res,cnt
if __name__=="__main__":
    Q=query(sys.argv[1]); T={l.split("\t")[0]:l.split("\t")[4] for l in open(sys.argv[3]).read().splitlines()[1:]}; M=float(sys.argv[5]) if len(sys.argv)>5 else 8
    with open(sys.argv[4],"w") as g:
        for p in sys.argv[6:]+sorted(glob.glob(sys.argv[2]+"/*/a.mp3")):
            r,c=match(Q,p,M); nm=T.get(os.path.basename(os.path.dirname(p)),os.path.basename(p)); print(nm,"%d comparisons"%c,*("%s %.3f %s"%(k,v[0],v[1:]) for k,v in r.items()),sep="\t",file=g,flush=True)
