"""Q1c of CHECKS.txt: at which height does LOCK's right channel stand during its silences?
  python -I -B levels.py SEQ.so WORKFOLDER DOOM3.exe Hearthstone.exe > levels.txt        WORKFOLDER holds lock.f32 (LOCK's sound, two channels, 48,000 a second)"""
import sys, os, ctypes, collections, numpy as np
from scipy.signal import lfilter
L=ctypes.CDLL(sys.argv[1]); W=sys.argv[2]; B=11815.4; P=B/160
def decode(a): n=len(a)//33; o=np.zeros(n*160,"<i2"); a=np.ascontiguousarray(a[:n*33]); L.decode(a.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(n),o.ctypes.data_as(ctypes.c_void_p)); return o
def steps(path):
    x=np.fromfile(path,"<f4").reshape(-1,2)[:,1].astype(float); c=np.r_[0,np.cumsum(x)]; e=np.arange(15*P,len(x),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P; v[1:]-=.9535*v[:-1]; return v
def silences(v,first,least=5):
    w=np.convolve(v,np.ones(3)/3,"same"); b=w[:len(w)//160*160].reshape(-1,160); q=np.sqrt((b*b).sum(1))<.02; d=np.diff(np.r_[0,q.astype(int),0]); a,z=np.flatnonzero(d==1),np.flatnonzero(d==-1); return [(i,j) for i,j in zip(a,z) if j-i>=least and j>first],q
def level(v,i,j,q):
    """height in the silence i..j as a share of the span of the two loud blocks before, and of the two after: 0 lowest, 1 highest point"""
    out=[]
    for side in (0,1):
        s=(i-2)*160 if side==0 else (j-1)*160; e=(i+1)*160 if side==0 else (j+2)*160
        if s<0 or e>len(v): out.append(np.nan); continue
        x=np.cumsum(v[s:e]); f=x[-120:-10] if side==0 else x[10:120]; l=x[:320] if side==0 else x[160:]; l=np.convolve(l,np.ones(3)/3,"valid"); out.append((np.median(f)-l.min())/max(1e-9,np.ptp(l)))
    return out
cl=lambda f:"?" if np.isnan(f) else "TOP" if f>=.85 else "BOTTOM" if f<=.15 else "MIDDLE"
def sound(d,path):
    n=int(len(d)*P); y=np.interp(np.arange(n)/P,np.arange(len(d)),d).astype("f4"); y=np.r_[np.zeros(int(15*P),"f4"),y]; y*=.25/np.sqrt((y*y).mean()); y=y.clip(-1,1); np.stack([y*0,y],1).astype("<f4").tofile(path+".in")
    os.system(f"ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i {path}.in -c:a libopus -b:a 128k {path}.webm </dev/null && ffmpeg -nostdin -v error -y -i {path}.webm -f f32le {path}.f32 </dev/null")
if __name__=="__main__":
    good=[0,0]
    for p in sys.argv[3:]:
        a=np.fromfile(p,"u1"); g=np.random.default_rng(4); nm=os.path.basename(p)
        for back in (0,1):
            for t in range(4):
                n=1500; k=0
                while True:
                    k+=1; o=int(g.integers(0,len(a)-33*n)); d=decode(a[o:o+33*n]); r=d.reshape(-1,160).astype(int); fl=np.ptp(r,1)<33; e=np.diff(np.r_[0,fl.astype(int),0]); ln=np.flatnonzero(e==-1)-np.flatnonzero(e==1)
                    if ((ln>=5).sum()>=4) or k>3000: break
                d=d[::-1] if back else d; r=d.reshape(-1,160).astype(int); sound(lfilter([1,-1],[1,-.9535],d/32768.),W+"/lev"); v=steps(W+"/lev.f32"); s,q=silences(v,0); c=collections.Counter(); 
                for i,j in s:
                    if i<3 or j>len(r)-3: continue
                    tr=r[(i+j)//2]; ts=[]
                    if np.ptp(tr)>=33: c["not a flat block"]+=1; continue
                    for side,f in enumerate(level(v,i,j,q)):
                        nb=r[i-2:i] if side==0 else r[j:j+2]; tf=(tr[0]-nb.min())/max(1,np.ptp(nb)); ok=cl(f)==cl(tf); good[0]+=ok; good[1]+=1; c[cl(tf)+(" read as "+cl(f))]+=1
                print("control",nm,"from byte",o,"backwards" if back else "forwards",dict(c),flush=True)
    print("CONTROL: sides classed correctly",good[0],"of",good[1])
    v=steps(W+"/lock.f32"); s,q=silences(v,0); print("LOCK, silences of 5 blocks and more: start s, blocks, height before, class, height after, class")
    for i,j in s: f=level(v,i,j,q); print("%9.2f %5d  %6.2f %-6s %6.2f %s"%((15*P+i*B)/48000,j-i,f[0],cl(f[0]),f[1],cl(f[1])))
    x=np.fromfile(W+"/lock.f32","<f4").reshape(-1,2)[:,1]; print("LOCK right: greatest and lowest height",x.max(),x.min())
    b=v[:len(v)//160*160].reshape(-1,160)[140:6460]; sp=[np.ptp(np.cumsum(r)) for r in b if np.sqrt((r*r).sum())>.1]; print("span of a loud block after undoing the filter, 10/50/90/99 of 100:",np.percentile(sp,[10,50,90,99]).round(3))
