"""Own videos: the real bars and places of marks, new marks in a known order, compressed like RATE (vp8) or BELT (h264).   used by control.py"""
import subprocess,re,glob,collections,numpy as np
from common import *
SIZE=2500
M=10   # ten equally common marks
def text_codes():
    t=re.sub(r"\s+"," "," ".join(open(p).read() for p in sorted(glob.glob("wiki/pages/**/*.md",recursive=True)))).lower(); s=[c for c,_ in collections.Counter(t).most_common(35)]; return np.array([s.index(c) for c in t if c in s])
def order(cause,n,r,TX,bright,m=None):
    "n sets x 40 marks (4 lines of 10), numbers 0 to 9; and the strength used"
    f=lambda *z:r.integers(0,M,z); a=f(n,40)
    if cause in "ND": return a,"0"
    if cause=="A":
        m=r.uniform(.12,.4) if m is None else m; nxt=r.permutation(M); hit=r.random((n,40))<m
        for p in range(1,40): a[:,p]=np.where(hit[:,p],nxt[a[:,p-1]],a[:,p])
        return a,f"{m:.2f}"
    if cause=="B":
        m=r.uniform(.2,.7) if m is None else m; k=int(r.integers(30,300)); st=f(k,5); b=a.reshape(n,8,5); hit=r.random((n,8))<m; b[hit]=st[r.integers(0,k,hit.sum())]; return b.reshape(n,40),f"{m:.2f} of {k}"
    if cause=="C":
        m=r.uniform(.25,.7) if m is None else m; L=int(r.integers(200,1500)); t=np.convolve(r.normal(size=n+4*L),np.hanning(2*L),"same")[2*L:2*L+n]; t=(t-t.mean())/t.std()*m
        P=np.cumsum(np.exp(t[:,None]*bright),1); P/=P[:,-1:]; return np.minimum((r.random((n,40))[:,:,None]>P[:,None,:]).sum(-1),M-1),f"{m:.2f} over {L}"
    if cause=="E":
        m=r.uniform(.5,1) if m is None else m; two=r.random()<.5; j=r.integers(0,len(TX)-n*40); t=TX[j:j+n*40]
        if two: t=np.stack([t//10,t%10],1).ravel()[:n*40]
        t=t.reshape(n,40)%M; w=r.permutation(M); return np.where(r.random((n,40))<m,w[t],a),f"{m:.2f} "+("two marks a letter" if two else "one mark a letter")
def table(Z):
    "ten marks in seven shapes: levels of each mark, effect on the next, shape of each mark. Z from step0d.py (ten groups, two rare, one pair cut)"
    T,S,n=Z["T"],Z["S"],None; T7=[]; S7=[]; g=[]
    use=[k for k in range(len(T)) if not (T[k][1]>232 and T[k][3]<215)]          # leaves out the two rare ones
    F=[k for k in use if T[k][3]>220]                                              # the pair cut in two
    for k in use:
        if k in F[1:]: continue
        T7.append(T[F].mean(0) if k==F[0] else T[k]); S7.append(S[F].mean(0) if k==F[0] else S[k])
    T7,S7=np.array(T7),np.array(S7); two=[k for k in range(len(T7)) if (T7[k][3]>220 or (T7[k][1]<175))]; sh=np.array(list(range(len(T7)))+two); return T7,S7,sh
def draw(bars,lit,a,T7,S7,sh,black=16.,left=1.):
    "bars n x 50 heights, lit n x 4 x 10, marks a n x 40 -> frames of brightness"
    n=len(a); y=np.full((n,50,50),16.,np.float32); y[:,:38]=np.where(np.arange(38)[::-1][None,:,None]<np.maximum(bars,1)[:,None,:],235,black)
    q=sh[a].reshape(n,4,10); v=T7[q].copy(); v[:,:,1:]+=left*S7[q[:,:,:-1]]; v=np.where(lit[...,None],v,16.).reshape(n,4,10,2,2).transpose(0,1,3,2,4).reshape(n,4,2,20)
    for l in range(4):
        r0=39+3*l; k=min(2,50-r0); y[:,r0:r0+k,:20]=v[:,l,:k]
    return y.clip(0,255)
CODEC={"vp8":["-c:v","libvpx","-b:v","27k","-qmin","4","-qmax","48","-quality","good","-cpu-used","1","-g","128","-auto-alt-ref","0"],"h264":["-c:v","libx264","-profile:v","baseline","-preset","medium","-refs","1","-b:v","41700","-maxrate","60k","-bufsize","120k","-x264-params","threads=1:lookahead_threads=1"],
 "vp8fine":["-c:v","libvpx","-b:v","2M","-qmin","0","-qmax","4","-quality","good","-cpu-used","1","-g","128","-auto-alt-ref","0"]}
def squeeze(y,codec,path,hold=1):
    "compress and read again; hold = frames a set stays; returns brightness x 64 like extract.py, and bytes a frame"
    ext="webm" if codec.startswith("vp8") else "mp4"; f=f"{path}.{ext}"; raw=np.repeat(np.asarray(y).clip(0,255).round().astype(np.uint8),hold,0); u=bytes([128])*1250; data=b"".join(x.tobytes()+u for x in raw)
    subprocess.run(["nice","ffmpeg","-nostdin","-y","-v","error","-threads","1","-f","rawvideo","-pix_fmt","yuv420p","-s","50x50","-r","30","-i","pipe:0",*CODEC[codec],"-threads","1",f],input=data,check=True)
    a=np.frombuffer(subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,3750)[:,:2500].reshape(-1,50,50)
    a=a[:len(a)//hold*hold].reshape(-1,hold,50,50); return (a.mean(1)*64+.5).astype(np.uint16),__import__("os").path.getsize(f)/len(raw)

def places(z):
    "heights of the bars and places of the marks of real sets, z = brightness"
    m=len(z); return (z[:,:38]>125.5).sum(1),np.stack([z[:,39+3*l:41+3*l,:20].mean(1).reshape(m,10,2).mean(-1)>60 for l in range(4)],1)
