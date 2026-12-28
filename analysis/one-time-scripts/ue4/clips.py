from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import numpy as np,pickle
B=np.arange(256)
def alaw():
    t=[]
    for b in range(256):
        i=b^0x55;m=(i&15)<<4;e=(i&0x70)>>4
        v=m+8 if e==0 else (m+0x108)<<(e-1)
        t.append(v if i&0x80 else -v)
    return np.array(t)/32768
TAB={'u8':(B-128)/128,'s8':((B+128)%256-128)/128,'alaw':alaw()}
CL={'8f9439bb':('u8',2),'d66ea459':('s8',1),'fa8ce465':('alaw',1),'d23dbbbe':('s16',1),'ff765913':('s16',1)}
P=PROJECT + '/analysis/season15/inputs/noise.pkl'
def load():
    d=pickle.load(open(P,'rb'));o={}
    for k,(e,ch) in CL.items():
        a=[v for m,v in d.items() if m.startswith(k)][0]['a'].astype('f8')
        o[k]=(a[1600:].reshape(-1) if ch==2 else a[1600:,0])
    return o
fc=.71;t=np.arange(-12,13);H=np.sinc(fc*t)*fc*np.hamming(25);H/=H.sum()
def lp(x,ch):
    if ch==1:return np.convolve(x,H,'same')
    n=len(x)//2*2;y=np.zeros(n)
    for c in(0,1):y[c::2]=np.convolve(x[:n][c::2],H,'same')
    return y
def synth(b,e,ch,ph=0):
    """bytes->heard signal; for s16, ph 0/1 = byte alignment; ch2 u8: even alignment ph"""
    b=np.frombuffer(b,'u1')[ph:]
    if e=='s16':
        b=b[:len(b)//2*2];x=b.view('<i2')/32768.
    else:x=TAB[e][b]
    return lp(x,ch)
def ncc(sig,tm):
    """sliding NCC of template tm within sig"""
    n=len(tm);N=1<<int(np.ceil(np.log2(len(sig)+n)));tm=tm-tm.mean()
    c=np.fft.irfft(np.fft.rfft(sig,N)*np.conj(np.fft.rfft(tm,N)),N)[:len(sig)-n+1]
    cs=np.r_[0,np.cumsum(sig)];c2=np.r_[0,np.cumsum(sig*sig)]
    v=(c2[n:]-c2[:-n])-(cs[n:]-cs[:-n])**2/n
    return c/np.sqrt(np.maximum(v,1e-3)*(tm@tm))
