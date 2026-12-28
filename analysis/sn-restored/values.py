"""The values themselves: the averaged sample at 8 values a cycle against ⊕BELT 0 left at its known clock. python -B values.py"""
from lib import *
def read(x,fs,rate,t0,n,top): 
    "heights at t0 + i/rate; sound cut at top"
    N=sf.next_fast_len(len(x)+4000,real=True); X=sf.rfft(x-x.mean(),N); X[int(top*N/fs):]=0; u=sf.irfft(np.r_[X,np.zeros(N*4-N//2,X.dtype)],N*8)*8; return np.interp((t0+np.arange(n)/rate)*fs*8,np.arange(len(u)),u)
def match(v,B):
    v=v-v.mean(); n=len(v); c=np.correlate(B,v,"valid"); s=np.cumsum(np.r_[0,B]); q=np.cumsum(np.r_[0,B*B]); e=q[n:]-q[:-n]-(s[n:]-s[:-n])**2/n; return c/np.sqrt(np.maximum(e,1e-9)*(v@v))
if __name__=="__main__":
    y=np.load(W/"sample.npy"); x=decode(path("BE0"))[0][int(277.5*SR):int(280.5*SR)].astype(np.float64); res=[]
    for F in np.arange(375.70,375.96,.02):
        for ph in np.arange(0,1,.125):
            v=read(y,FS,8*F,ph/8/F,int(.89*8*F),1503)
            for pb in (0,.25,.5,.75):
                B=read(x,SR,9127.7,pb/9127.7,int(2.98*9127.7),4500); m=match(v,B); res.append((m.max(),F,ph,pb,int(m.argmax())))
    b=max(res); print("whole sample: likeness %.3f at F %.2f, phase %.3f / %.2f, place %.4f s"%(b[0],b[1],b[2],b[3],277.5+(b[4]+b[3])/9127.7)); _,F,ph,pb,at=b; v=read(y,FS,8*F,ph/8/F,int(.89*8*F),1503); B=read(x,SR,9127.7,pb/9127.7,int(2.98*9127.7),4500)
    for i in range(0,len(v)-299,300):
        w=v[i:i+300]; m=match(w,B); o=np.r_[m[:max(0,at+i-3)],m[at+i+4:]]; r=match(w[::-1],B).max(); d=lambda q:(q[:296].reshape(-1,8)-q[:296].reshape(-1,8).mean(0)).ravel(); e=np.corrcoef(d(w),d(B[at+i:at+i+300]))[0,1] if at+i+300<=len(B) else np.nan
        print("values %4d-%4d (%.2f s): at the same place %.3f; mean row taken out %.3f; best elsewhere %.3f, backwards %.3f"%(i,i+300,i/8/F,m[at+i] if at+i<len(m) else np.nan,e,o.max(),r))
