"""Q1c of CHECKS.txt, second reading: at which height does LOCK's right channel stand during its silences?
  python -I -B levels.py SEQ.so WORKFOLDER DOOM3.exe Hearthstone.exe > levels.txt        WORKFOLDER holds lock.f32 (LOCK's sound, two channels, 48,000 a second)"""
import sys, os, ctypes, collections, numpy as np
from scipy.signal import lfilter
L=ctypes.CDLL(sys.argv[1]); W=sys.argv[2]; B=11815.4; P=B/160; OPUS=.9714
def decode(a): n=len(a)//33; o=np.zeros(n*160,"<i2"); a=np.ascontiguousarray(a[:n*33]); L.decode(a.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(n),o.ctypes.data_as(ctypes.c_void_p)); return o
def read(path):
    x=np.fromfile(path,"<f4").reshape(-1,2)[:,1].astype(float); c=np.r_[0,np.cumsum(x)]; e=np.arange(15*P,len(x),P); return np.diff(np.interp(e,np.arange(len(c)),c))/P
def quiet(v):
    w=v.copy(); w[1:]-=.9535*v[:-1]; w=np.convolve(w,np.ones(3)/3,"same"); b=w[:len(w)//160*160].reshape(-1,160); return b,np.sqrt((b*b).sum(1))<.02
def runs(q): d=np.diff(np.r_[0,q.astype(int),0]); return list(zip(np.flatnonzero(d==1),np.flatnonzero(d==-1)))
def undo(v,a2): return lfilter([1,-(OPUS+a2),OPUS*a2],[1],v)
def fit(v):
    """strength of the second filter: four like blocks in a row must come out alike, apart from a slope"""
    b,q=quiet(v); n=np.sqrt((b*b).sum(1)); lk=(b[1:]*b[:-1]).sum(1)/np.maximum(n[1:]*n[:-1],1e-9)>.98; I=[i for i in range(2,len(b)-5) if lk[i-1:i+3].all() and not q[i-1:i+4].any()]; I=I[::max(1,len(I)//150)]; best=[]
    for a2 in np.arange(.94,1.0001,.0025):
        u=undo(v,a2); er=[]
        for i in I: x=np.cumsum(np.cumsum(u[i*160:(i+4)*160])); r=x[160:]-x[:-160]; er.append(np.std(r-np.polyval(np.polyfit(np.arange(480),r,1),np.arange(480)))/np.std(x-np.polyval(np.polyfit(np.arange(640),x,1),np.arange(640))))
        best.append((np.median(er),a2))
    return min(best)
def level(u,i,j):
    out=[]
    for side in (0,1):
        s,e=((i-2)*160,(i+1)*160) if side==0 else ((j-1)*160,(j+2)*160)
        if s<0 or e>len(u): out.append(np.nan); continue
        x=np.cumsum(np.cumsum(u[s:e])); t=np.arange(480); f=slice(330,470) if side==0 else slice(10,150); x-=np.polyfit(t[f],x[f],1)[0]*t; l=np.convolve(x[:316] if side==0 else x[164:],np.ones(3)/3,"valid"); out.append((np.median(x[f])-l.min())/max(1e-9,np.ptp(l)))
    return out
def side_of(v,i): return 1 if v[i*160+5:i*160+45].mean()>0 else -1                # from above: 1
cl=lambda f:"?" if np.isnan(f) else "TOP" if f>=.85 else "BOTTOM" if f<=.15 else "MIDDLE"
def sound(d,path):
    n=int(len(d)*P); y=np.interp(np.arange(n)/P,np.arange(len(d)),d).astype("f4"); y=np.r_[np.zeros(int(15*P),"f4"),y]; np.stack([y*0,y],1).astype("<f4").tofile(path+".in")
    os.system(f"ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i {path}.in -c:a libopus -b:a 128k {path}.webm </dev/null && ffmpeg -nostdin -v error -y -i {path}.webm -f f32le {path}.f32 </dev/null")
if __name__=="__main__":
    good=[0,0]; sg=collections.Counter()
    for p in sys.argv[3:]:
        a=np.fromfile(p,"u1"); g=np.random.default_rng(4); nm=os.path.basename(p)
        for back in (0,1):
            for t in range(4):
                n=1500; k=0
                while True:
                    k+=1; o=int(g.integers(0,len(a)-33*n)); d=decode(a[o:o+33*n]); r=d.reshape(-1,160).astype(int); ln=[j-i for i,j in runs(np.ptp(r,1)<33)]
                    if sum(x>=5 for x in ln)>=4 or k>3000: break
                d=d[::-1] if back else d; r=d.reshape(-1,160).astype(int); sound(lfilter([1,-1],[1,-.98],d/32768.),W+"/lev"); v=read(W+"/lev.f32"); er,a2=fit(v); u=undo(v,a2); c=collections.Counter()
                for i,j in runs(quiet(v)[1]):
                    if j-i<5 or i<3 or j>len(r)-3: continue
                    tr=r[(i+j)//2]
                    if np.ptp(tr)>=33: c["not a flat block"]+=1; continue
                    sg["scale's "+("top" if tr[0]>0 else "bottom")+", wave returns from "+("above" if side_of(v,i)>0 else "below")]+=1
                    for side,f in enumerate(level(u,i,j)):
                        nb=r[i-2:i] if side==0 else r[j:j+2]; tf=(tr[0]-nb.min())/max(1,np.ptp(nb)); ok=cl(f)==cl(tf); good[0]+=ok; good[1]+=1; c[cl(tf)+(" read as "+cl(f))]+=1
                print("control",nm,"from byte",o,"backwards" if back else "forwards","second filter .98, fitted %.4f |"%a2,dict(c),flush=True)
    print("CONTROL: sides classed correctly",good[0],"of",good[1],"|",dict(sg),flush=True)
    v=read(W+"/lock.f32"); er,a2=fit(v); u=undo(v,a2); print("LOCK: second filter fitted %.4f, left over %.3f"%(a2,er)); print("LOCK, silences of 5 blocks and more: start s, blocks, height before, class, height after, class, returns from")
    for i,j in runs(quiet(v)[1]):
        if j-i>=5: f=level(u,i,j); print("%9.2f %5d  %6.2f %-6s %6.2f %-6s %s"%((15*P+i*B)/48000,j-i,f[0],cl(f[0]),f[1],cl(f[1]),"above" if side_of(v,i)>0 else "below"))
