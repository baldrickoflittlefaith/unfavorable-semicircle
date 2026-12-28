# picture finder: local-prominence of autocorrelation at row width w, for block-reduced audio
import numpy as np
from PIL import Image
def red(x,B,how,off=0):
    x=x[off:];n=len(x)//B
    if B==1: return x.copy() if how!='abs' else np.abs(x)
    y=x[:n*B].reshape(n,B)
    if how=='mean': return y.mean(1)
    if how=='rms': return np.sqrt((y*y).mean(1))
    if how=='pp': return y.max(1)-y.min(1)
    if how=='max': return y.max(1)
    if how=='min': return y.min(1)
def acf(v,L):
    v=v-v.mean();n=len(v);s=v.std()
    if s<1e-7: return None
    v=np.clip(v/s,-3,3)
    N=1<<int(np.ceil(np.log2(n+L+1)))
    F=np.fft.rfft(v,N);a=np.fft.irfft(F*F.conj(),N)[:L+1]
    a/=np.arange(n,n-L-1,-1);return a/a[0]
def score(v,lo=20,hi=1500):
    """returns (z, w, r(w), r(2w), lift) : lift=r(w)-median of surrounding lags; z = lift/ robust sd of lifts"""
    hi=min(hi,len(v)//4)
    if hi<=lo+40: return None
    a=acf(v,hi*2+2)
    if a is None: return None
    k=15
    pad=np.pad(a,k,mode='reflect')
    med=np.median(np.lib.stride_tricks.sliding_window_view(pad,2*k+1),1)
    d=a-med; dd=d[lo:hi]
    sd=max(1.4826*np.median(np.abs(dd)),1/np.sqrt(len(v)))
    i=int(np.argmax(dd));w=lo+i
    return dd[i]/sd,w,a[w],a[2*w],dd[i]
def draw(v,w,out=None,scale=1,rows=None,frac=None):
    if frac: # fractional width
        R=int(len(v)/frac)-1;idx=(np.arange(R)[:,None]*frac+np.arange(int(frac))).round().astype(int);im=v[idx]
    else:
        R=len(v)//w;im=v[:R*w].reshape(R,w)
    if rows: im=im[:rows]
    lo,hi=np.percentile(im,[1,99]);im=np.clip((im-lo)/(hi-lo+1e-9),0,1)*255
    p=Image.fromarray(im.astype('u1'))
    if scale!=1:p=p.resize((int(p.width*scale),int(p.height*scale)),0)
    if out:p.save(out)
    return p
