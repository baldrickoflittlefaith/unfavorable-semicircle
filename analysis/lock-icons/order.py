"""B of CHECKS.txt: in which order, and as which kind of number, were the icon's bytes played? For every order of red, green, blue and
see-through (24), signed or unsigned, icon mirrored or not: how much of the sound does the best short filter (24 bytes long) explain on
rows it was not fitted to?   python3 -I -B analysis/lock-icons/order.py LOCK.f32 > analysis/lock-icons/order.txt"""
import numpy as np, sys, itertools
from PIL import Image
x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,0].astype(float)
im=np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGBA").resize((256,256),Image.LANCZOS)).astype(int)
def fit(s,a,K=12,cut=.5):
    X=np.stack([np.roll(s,k) for k in range(-K,K+1)]+[np.ones(len(s))],1)[K:-K]; y=a[K:-K]; n=int(len(y)*cut)
    h=np.linalg.lstsq(X[:n],y[:n],rcond=None)[0]; e=y[n:]-X[n:]@h; return 1-e.var()/y[n:].var(), h
if __name__=="__main__":
    out=[]
    for off in range(0,32,8):
        a=x[off:off+(264*256*4)*32].reshape(-1,32).mean(1)
        lo=52*1024; seg=a[lo:lo+88*1024]
        for mir in (0,1):
            m=im[:,::-1] if mir else im
            for o in itertools.permutations("RGBA"):
                b=m[...,["RGBA".index(c) for c in o]].reshape(-1)
                for sg in (0,1):
                    s=np.where(b>127,b-256,b) if sg else b
                    s=s.astype(float)
                    # place by cross-correlation of steps, near the known position
                    A=np.fft.rfft(np.diff(seg,append=0),1<<19); B=np.fft.rfft(np.diff(s,append=0),1<<19)
                    c=np.fft.irfft(B*A.conj(),1<<19)[:len(s)-len(seg)]; q=int(abs(c).argmax())
                    r,h=fit(s[q:q+len(seg)],seg); out.append((r,off,"mirrored" if mir else "as is","".join(o),"signed" if sg else "unsigned",q//1024,q%1024))
    out.sort(reverse=True); print(len(out),"fits; share of the sound explained on unseen rows, slot start, way round, order in time, kind of number, icon row, byte")
    for r in out[:16]: print(f"{r[0]:.3f}",*r[1:])
    seen=set()
    print("best for each order:")
    for r in out:
        if r[3] not in seen: seen.add(r[3]); print(f"{r[0]:.3f}",*r[1:])
