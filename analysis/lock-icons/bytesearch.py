"""G of CHECKS.txt: looks for the raw bytes of every bitmap and icon in id Software's Doom 3 source, played backwards, anywhere in LOCK's left channel.
Bytes go through the filter learned on Hearthstone. Likeness 1 is identical, 0 none, minus is turned over. Luck: the same bytes shuffled in blocks of 16,
and the same bytes the right way round (not reversed).
  python3 -B analysis/lock-icons/bytesearch.py LOCK.f32 DOOM3FOLDER star > analysis/lock-icons/bytesearch-star-filter.txt
Without the last word it uses the filter learned on Hearthstone, as first planned (bytesearch.txt)."""
import sys,os,glob,struct; sys.path.insert(0,"analysis/lock-icons")
from decode import *
PER=32.6977
def parts(f):
    """(name, bytes) as the resource compiler stores them: a bitmap without its 14-byte file header, each icon picture by itself"""
    b=open(f,"rb").read(); n=os.path.basename(f)
    if n.lower().endswith(".bmp"): return [(n,b[14:])]
    k=struct.unpack("<H",b[4:6])[0]; o=[]
    for i in range(k):
        w,h,c,_,p,bits,size,off=struct.unpack("<BBBBHHII",b[6+16*i:22+16*i]); o.append((f"{n} {w or 256}x{h or 256} {struct.unpack('<H',b[off+14:off+16])[0]}-bit",b[off:off+size]))
    return o
def star_filter(x,D,LL=24):
    """the filter learned on the 48-pixel star at 4:30 alone, centred"""
    b=dict(parts(D+"/doom.ico"))["doom.ico 48x48 32-bit"]; b=np.frombuffer(b,np.uint8)[::-1].astype(float); y=slots(x,274.41*R+9*PER/2,len(b),PER); u=up(b-b.mean())
    A=np.stack([np.roll(u,k) for k in range(-LL,LL+1)],1); G=A.T@A; return np.linalg.solve(G+np.eye(len(G))*1e-4*np.trace(G)/len(G),A.T@(y-y.mean()))
class Finder:
    def __init__(s,x,w,per=PER):
        s.per=per; n=int((len(x)-64)/per)-2; y=slots(x,0,n,per); s.y=np.diff(y,append=y[-1]); s.w=w; s.N=1<<int(np.ceil(np.log2(len(s.y)+300000))); s.F=np.fft.rfft(s.y,s.N); s.c=np.r_[0,np.cumsum(s.y**2)]
    def find(s,b,top=1): return s._run(b,top)[1]
    def at(s,b): q,o=s._run(b,1); return q,o[0]
    def _run(s,b,top):
        t=fftconvolve(up(np.frombuffer(b,np.uint8)[::-1].astype(float)),s.w,"same"); t=np.diff(t,append=t[-1]); t-=t.mean(); m=len(t)
        c=np.fft.irfft(s.F*np.fft.rfft(t,s.N).conj(),s.N)[:len(s.y)-m]; e=np.sqrt(np.maximum(s.c[m:]-s.c[:-m],1e-12))[:len(c)]; q=np.where(e>np.median(e)*.05,c/(e*np.sqrt((t**2).sum())),0); q0=q.astype(np.float32); o=[]
        for _ in range(top):
            i=int(abs(q).argmax()); o.append((round(float(q[i]),3),round(i*s.per/2/R,2))); q[max(0,i-400):i+400]=0
        return q0,o
if __name__=="__main__":
    x=load(sys.argv[1]); w,r=learn(x); w=star_filter(x,sys.argv[2]) if "star" in sys.argv else w; F=Finder(x,w); rng=np.random.default_rng(0)
    print(f"filter explains {r:.3f} of the unseen half of the icon"); print("piece, bytes: best three places (likeness, second in LOCK) | shuffled | not reversed")
    done=set(); worst=0; k=0
    for f in sorted(glob.glob(sys.argv[2]+"/*")):
        if not f.lower().endswith((".bmp",".ico")): continue
        for n,b in parts(f):
            if b in done or len(b)<700: continue
            done.add(b); k+=1; a=F.find(b,3); m=len(b)//16; u=np.frombuffer(b[:m*16],np.uint8).reshape(m,16); s=F.find(u[rng.permutation(m)].tobytes())[0]; fw=F.find(b[::-1])[0]
            print(f"{n:44s}{len(b):7d}: {a} | {s} | {fw}",flush=True)
    print(k,"pieces compared, three ways each")
