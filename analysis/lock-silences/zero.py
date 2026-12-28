"""Q1c of CHECKS.txt, third reading: the absolute height of LOCK's silences on a scale from -1 (lowest height GSM can give) over 0 (true silence) to 1.
  python -I -B zero.py SEQ.so WORKFOLDER DOOM3.exe Hearthstone.exe > zero.txt"""
import sys, os, collections, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from levels import decode, read, quiet, runs, sound, OPUS, P, B; from scipy.signal import lfilter
W=sys.argv[2]
def edges(v,q):
    out=[]
    for i,j in runs(q):
        if j-i<4 or i<3: continue
        out.append(v[(i-1)*160+3:(i+1)*160])
    return out
def fit(v,q):
    """the two decays that, together, explain the falling edge of every silence"""
    Y=np.array(edges(v,q)); n=np.arange(Y.shape[1]); best=(9e9,)
    for a in np.arange(.94,.9981,.001):
        for b in np.arange(a+.001,.9995,.001):
            Q,_=np.linalg.qr(np.c_[a**n,b**n]); r=Y-(Y@Q)@Q.T; e=np.median((r*r).sum(1)/(Y*Y).sum(1))
            if e<best[0]: best=(e,a,b)
    return best
def absolute(v):
    b,q=quiet(v); n=np.sqrt((b*b).sum(1)); e,a1,a2=fit(v,q); u=lfilter([1,-(a1+a2),a1*a2],[1],v); w=lambda x:np.convolve(x,np.ones(3)/3,"valid"); out=[]; sp=[]
    for i,j in runs(q):
        if j-i<4: continue
        r=[]
        for side in (0,1):
            s,t=((i-3)*160,(i+1)*160) if side==0 else ((j-1)*160,(j+3)*160)                 # before: two loud blocks, then two flat ones; after: one flat, three loud
            if s<0 or t>len(u) or (side==0 and q[i-3:i-1].any()) or (side==1 and q[j:j+3].any()): r.append(np.nan); continue
            x=np.cumsum(np.cumsum(u[s:t])); n=np.arange(640); f=slice(335,630) if side==0 else slice(8,150); x-=np.polyfit(n[f],x[f],1)[0]*n; l=w(x[:316] if side==0 else x[164:]); r.append((np.median(x[f])-l.min(),l.max()-np.median(x[f]))); sp.append(np.ptp(l))
        out.append((i,j,r))
    full=np.percentile(sp,90)/2; return (a1,a2),e,full,out
def height(r,full):
    """from the distance to the lowest point beside it; the loud blocks are taken to reach the lower limit, as nearly all do"""
    return np.nan if isinstance(r,float) else r[0]/full-1
if __name__=="__main__":
    C=collections.Counter(); C2=collections.Counter()
    for p in sys.argv[3:]:
        a=np.fromfile(p,"u1"); g=np.random.default_rng(9); nm=os.path.basename(p)
        for t in range(6):
            n=1500
            for _ in range(3000):
                o=int(g.integers(0,len(a)-33*n)); d=decode(a[o:o+33*n]); r=d.reshape(-1,160).astype(int); k=[j-i for i,j in runs(np.ptp(r,1)<33)]
                if sum(x>=5 for x in k)>=3 and np.ptp(r[:3],1).max()>33 and np.ptp(r[-3:],1).min()>33: break
            r=np.concatenate([np.zeros((10,160),int),r[np.argmax(np.ptp(r,1)>33):],np.zeros((10,160),int)]); d=r.ravel()/32768.; d,r=(d[::-1],r[::-1,::-1]) if t%2 else (d,r); sound(lfilter([1,-1],[1,-.9816],d),W+"/zero"); v=read(W+"/zero.f32"); al,e,full,S=absolute(v); line=[]
            for i,j,h in S:
                tr=r[(i+j)//2]
                if np.ptp(tr)>33: continue
                kind="zero" if abs(tr[0])<33 else "bottom" if tr[0]<0 else "top"
                for x in h: 
                    z=height(x,full)
                    if np.isnan(z): continue
                    want={"zero":0,"bottom":-1,"top":1}[kind]; ok=abs(z-want)<=.25; C[kind,"read" if ok else "missed"]+=1; line.append("%s %.2f"%(kind,z)); both=min(x)/full>=.2; C2[("limit" if kind!="zero" else "zero"),"all"]+=1; C2[("limit" if kind!="zero" else "zero"),"both sides"]+=both
                    if e<.01: C2[("limit" if kind!="zero" else "zero"),"explained: all"]+=1; C2[("limit" if kind!="zero" else "zero"),"explained: both sides"]+=both
            print("control",nm,"byte",o,"backwards" if t%2 else "forwards","decays %.3f %.3f left over %.4f scale %.2f |"%(*al,e,full),", ".join(line),flush=True)
    print("CONTROL:",dict((" ".join(k),n) for k,n in C.items()))
    print("sound on both sides, 0.2 of the scale or more:",dict((" ".join(k),int(n)) for k,n in C2.items()))
    v=read(W+"/lock.f32"); al,e,full,S=absolute(v); print("LOCK: decays %.3f %.3f left over %.4f scale %.2f"%(*al,e,full)); print("start s, blocks, height by the block before, by the block after")
    for i,j,h in S: print("%9.2f %4d  %6.2f %6.2f | sound below and above, before: %s, after: %s"%((15*P+i*B)/48000,j-i,height(h[0],full),height(h[1],full),*("not measured" if isinstance(r,float) else "%.2f %.2f"%(r[0]/full,r[1]/full) for r in h)))
