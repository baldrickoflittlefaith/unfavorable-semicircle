"""Free speed around a place of ⊕BELT. python -B belt0.py SOUND SIDE SECOND SEMITONES [part start, length]"""
from lib import *; from sample import lay
def main(k,c,t,st,a=0.,L=.9):
    y=np.load(W/"sample.npy")[int(a*FS):int((a+L)*FS)]; z=np.load(W/"emph.npz"); em=lambda q:np.interp(q,z["f"],z["e"],right=0); y=shape(y,em); sp0=2**(st/12); x=decode(path(k))["LR".index(c)]; i0=int((t-1.5)*SR); s=x[i0:int((t+L/sp0+1.5)*SR)]; N=1<<18; X=np.fft.rfft(s-s.mean(),N); q=np.arange(len(X))*SR/N; r=[]
    for e in np.arange(-.02,.02001,.0005):
        sp=sp0*np.exp(e); u=np.fft.irfft(X*em(q/sp)*(q/sp<2300),N*2); n=int(len(s)/SR*sp*FS); w=np.interp(np.arange(n)/FS/sp*SR*2,np.arange(len(u)),u); v=lay(y,w); i=int(v.argmax()); r.append((float(v[i]),12*np.log2(sp),t-1.5+i/FS/sp,float(lay(y[::-1],w).max())))
    b=max(r); off=max(v[0] for v in r if abs(abs(12*np.log2(np.exp(.015)))-abs(v[1]-b[1]))<.02); print(k,c,"part %.2f+%.2f"%(a,L),"best %.3f at %.3f semitones, %.4f s; 1.5%% off %.3f; backwards highest %.3f"%(b[0],b[1],b[2],off,max(v[3] for v in r)),flush=True); return b
if __name__=="__main__": v=sys.argv[1:]; main(v[0],v[1],*(float(q) for q in v[2:]))
