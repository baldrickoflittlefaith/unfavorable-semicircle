# The grid test of ../love-sound/measure.py, with: the least silent stretch, left / right / mid, 44.1 and 48 kHz.
import sys,os,subprocess
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../love-sound')
import numpy as np, measure as m
B=576
def dec(f,rate,ss=None,t=None,data=None):          # -> (n, channels) float32 at `rate`
    ch=2; c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss else [])+(['-t',str(t)] if t else [])+['-i',f,'-map','0:a:0','-ac','2','-ar',str(rate),'-f','f32le','-']
    b=subprocess.run(c,capture_output=True,input=data).stdout; return np.frombuffer(b[:len(b)//8*8],'<f4').reshape(-1,2)
import ctypes
_l=ctypes.CDLL(os.environ['GRIDSO']); _f=np.ctypeslib.ndpointer('f4',flags='C'); _l.grid.argtypes=[_f,ctypes.c_int,_f,_f,_f,_f,_f,np.ctypeslib.ndpointer('f8')]
_A=[np.ascontiguousarray(q,dtype='f4') for q in (m.window(),m.M,m.Tm.T,m.CS,m.CA)]
def grid(x,G=1000):                                 # the same sums as measure.grid(x,G,0), in C (grid.c)
    G=min(G,len(x)//B-6); v=np.zeros(B); _l.grid(np.ascontiguousarray(x[:(G+6)*B],dtype='f4'),G,*_A,v)
    u=v-np.array([np.median(np.take(v,range(i-12,i+13),mode='wrap')) for i in range(576)])
    u=(u.reshape(9,64)-np.median(u.reshape(9,64),0)).ravel(); k=int(u.argmax()); far=np.abs((np.arange(576)-k+288)%576-288)>3
    return (u[k]-u[far].mean())/u[far].std(),k,u
def pick(x,G=1000):                                 # start (in samples, a multiple of 576) of the least silent stretch
    n=len(x)//B; q=x[:n*B].reshape(n,-1); loud=(np.ptp(q,axis=1)>=.002).astype(int); W=min(n,G+6)
    c=np.r_[0,np.cumsum(loud)]; s=c[W:]-c[:-W]; best=np.flatnonzero(s==s.max()); return int(best[len(best)//2])*B,s.max()/W
def treble(x,rate):                                 # level of 3.7-18.4 kHz against everything above 20 Hz, dB
    n=4096
    if len(x)<n: return -99.
    w=np.hanning(n); f=np.arange(n//2+1)*rate/n; k=np.lib.stride_tricks.sliding_window_view(x,n)[::n//2]; p=(np.abs(np.fft.rfft(k*w))**2).mean(0)+1e-30
    return 10*np.log10(p[(f>=3700)&(f<18400)].sum()/p[f>=20].sum())
def views(x):
    a,b=x[:,0],x[:,1]; mid=(a+b)/2
    if np.abs(a-b).max()<1e-3: return {'mono':mid}
    return {'L':a,'R':b,'mid':mid}
def test(get,G=1000,rates=(44100,48000),start=None):  # get(rate) -> stereo array. Returns best z, place, rate, side, and all tries
    out=[]
    for r in rates:
        x=get(r)
        for side,y in views(x).items():
            y=np.asarray(y,'f8')
            if len(y)<B*20: continue
            s,l=pick(y,G) if start is None else (int(start*r)//B*B,1)
            y=y[s:s+(G+6)*B]
            if np.abs(y).max()<1e-4: continue
            z,k,_=grid(y,G); out.append((float(z),int(k),r,side,round(s/r,1),round(float(l),2)))
    out=[o for o in out if o[0]==o[0]]
    return max(out) if out else None,out
