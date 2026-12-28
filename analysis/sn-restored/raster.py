"""Step 3. The averaged sample cut into cycles of 1/F. python -B raster.py"""
from lib import *; rng=np.random.default_rng(3); PH=32
def cycles(y,F,t0=0,fs=FS):
    u=sf.irfft(np.r_[sf.rfft(y),np.zeros(len(y)*7//2+1,np.complex64)][:len(y)*4+1],len(y)*8)*8; m=int((len(y)/fs-t0)*F)-1; t=(t0+(np.arange(m)[:,None]+np.arange(PH)[None]/PH)/F)*fs*8; return np.interp(t.ravel(),np.arange(len(u)),u).reshape(m,PH)
def shares(C): D=C-C.mean(0); s=np.linalg.svd(D,compute_uv=False)**2; return (s/s.sum())[:5]
def kernel(y,F,shuffle=False,fs=FS):
    "power between F/2 and 2,300 Hz explained by what lies below F/2, one kernel repeating each cycle; stretches of 10 cycles left out in turn"
    lo=shape(y,lambda f:(f<F/2)*1.,fs); hi=shape(y,lambda f:((f>=F/2)&(f<2300))*1.,fs); A=cycles(lo,F,fs=fs)[:,::8]; B=cycles(hi,F,fs=fs); n=len(A); X=np.stack([np.r_[A[i-2:i+3].ravel(),1] for i in range(2,n-2)]); Y=B[2:n-2]
    if shuffle: Y=Y[rng.permutation(len(Y))]
    g=np.arange(len(X))//10%5; r=a=0
    for q in range(5): u=g!=q; K=np.linalg.solve(X[u].T@X[u]+1e-3*np.trace(X[u].T@X[u])/X.shape[1]*np.eye(X.shape[1]),X[u].T@Y[u]); r+=((Y[~u]-X[~u]@K)**2).sum(); a+=(Y[~u]**2).sum()
    return 1-r/a
def rule(V,scales=np.arange(.6,6.1,.1)):
    "offset + size = next offset, best pair of columns; heights as shares of the widest range"
    V=V[:,::2]-np.median(V); V=V/np.abs(V).max(); b=(0,)
    for g in scales:
        z=np.exp(1j*np.pi*g*V); up=z[1:]*z[:-1].conj(); E=abs(z[:-1].conj().T@up)/len(up)-abs(up.mean(0))[None]; i=np.unravel_index(E.argmax(),E.shape); b=max(b,(float(E[i]),round(float(g),1),int(i[0])*2,int(i[1])*2))
    return b
def report(nm,C):
    k=[np.corrcoef(C[i],C[i+1])[0,1] for i in range(len(C)-1)]; h=C-C.mean(0); a=[np.corrcoef(h[:-q].ravel(),h[q:].ravel())[0,1] for q in range(1,min(len(C)-15,200))]; j=int(np.argmax(a[3:]))+3
    b=rule(C); up=rule(C[::-1]); sh=max(rule(C[rng.permutation(len(C))])[0] for _ in range(20)); print("%-34s %3d cycles; neighbours alike %.2f; mean shape holds %.2f of the power; shares of the shapes of the change %s (first two %.2f); returns best after %d cycles %.2f | rule: gain %.2f at %s, upwards %.2f, shuffled highest %.2f"%(nm,len(C),np.median(k),len(C)*(C.mean(0)**2).sum()/(C**2).sum(),np.round(shares(C),2),shares(C)[:2].sum(),j+1,a[j],b[0],b[1:],up[0],sh),flush=True)
if __name__=="__main__":
    y=np.load(W/"sample.npy"); F=375.84; C=cycles(y,F); report("sample, whole",C)
    for a,b in ((0,.18),(.2,.5),(.5,.62),(.55,.75),(.7,.9)): report("sample %.2f-%.2f s"%(a,b),C[int(a*F):int(b*F)])
    print("I: power above F/2 explained by what is below: %.3f; cycles in another order %.3f"%(kernel(y,F),max(kernel(y,F,True) for _ in range(20))))
    for nm,x in (("held",0),("lines",1)):                                     # reach of I: 340 random smooth values a second at F, held or joined by lines
        v=np.cumsum(rng.standard_normal(360)); v=v-np.convolve(v,np.ones(40)/40,"same"); t=np.arange(len(y)*8)/SR*F; v=np.r_[v]; s=v[t.astype(int)] if x==0 else np.interp(t,np.arange(360),v); s=resample_poly(s,1,8).astype(np.float32); s+=.1*s.std()*rng.standard_normal(len(s)).astype(np.float32); print("   made by us, %s: %.3f"%(nm,kernel(s,F)))
    # reach of the rule: the table of BELT 20 (rows of 5.2625 ms) with a row as long as 1/F, sent through H and Vorbis, restored
    x=decode(path("BE20"))[0][int(274.4*SR):int(275.3*SR)].astype(np.float32); sp=.0052625*F; f,g=gain()
    for lev in (None,20,6):
        X=np.fft.rfft(x,1<<18); q=np.arange(len(X))*SR/(1<<18); X[q*sp>2300]=0; u=np.fft.irfft(X,1<<20)*4; m=int(len(x)/sp)-10; s=np.interp(np.arange(m)*sp*4,np.arange(len(u)),u); s=shape(s,lambda z:np.interp(z,f,g),SR)
        if lev is not None: s=s+shape(rng.standard_normal(len(s)),lambda z:(z<2300)/(1+z/500),SR)*0+s.std()*10**(-lev/20)*(lambda w:w/w.std())(shape(rng.standard_normal(len(s)),lambda z:np.interp(z,f,g),SR))
        s=s/abs(s).max()*.7; b=subprocess.run(["ffmpeg","-nostdin","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","libvorbis","-q:a","4","-f","ogg","-"],input=s.astype(np.float32).tobytes(),capture_output=True).stdout
        d=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i","-","-ar",str(SR),"-ac","1","-f","f32le","-"],input=b,capture_output=True).stdout,"<f4"); r=restore(resample_poly(d,1,8).astype(np.float32)); report("table of BELT 20, noise %s dB under"%lev,cycles(r,F,(274.46-274.4)/sp)[:138])
    G=cycles(resample_poly(x,1,2).astype(np.float32),1/.0052625,.06,SR/2)[:138]; report("the same as posted in BELT 20",G)
