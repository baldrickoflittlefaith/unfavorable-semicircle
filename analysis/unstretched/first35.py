"""first35.py WORK : the first 35 s of FORM 1 don't match FORM 0 at the shared shift. Where do they fit, and what does FORM 0 have there instead? 3 s pieces under 2,000 Hz. Luck: the same pieces reversed."""
import sys; import numpy as np; from scipy.signal import resample_poly; from scipy.fft import rfft,irfft,next_fast_len
W=sys.argv[1]; F=4000; X={f'form{i}':resample_poly(np.load(f'{W}/form{i}.npy')[0],40,441).astype(float) for i in range(3)}; X['neo']=resample_poly(np.load(f'{W}/neo.npy')[0],40,441).astype(float)
P={}
for n,h in X.items(): N=next_fast_len(len(h)+3*F); e=np.r_[0,np.cumsum(h*h)]; P[n]=(N,rfft(h,N),e,h)
def scan(q,n,skip=None):
    N,FH,e,h=P[n]; L=len(q); r=irfft(np.conj(rfft(q,N))*FH,N)[:len(h)-L+1]; en=np.sqrt(np.maximum(e[L:]-e[:-L],0)); r=r/(en*np.sqrt(q@q)+1e-9); r[en<.1*np.median(en)]=0
    if skip is not None: r[max(0,skip-L):skip+L]=0
    i=int(r.argmax()); return float(r[i]),i/F
print('FORM 1, 3 s pieces from its first 48 s, best place in FORM 0 (and reversed), and in the rest of FORM 1')
for t in range(0,48,3): q=X['form1'][t*F:(t+3)*F]; a=scan(q,'form0'); b=scan(q[::-1],'form0'); c=scan(q,'form1',t*F); print('  %2d s: %.3f at %.3f (shift %.4f) | reversed %.3f | itself %.3f at %.2f'%(t,*a,a[1]-t,b[0],*c))
print('FORM 0, 3 s pieces from 205 to 250 s, best place in FORM 1')
for t in range(202,253,3): q=X['form0'][t*F:(t+3)*F]; a=scan(q,'form1'); b=scan(q[::-1],'form1'); print('  %d s: %.3f at %.3f (shift %.4f) | reversed %.3f'%(t,*a,t-a[1],b[0]))
