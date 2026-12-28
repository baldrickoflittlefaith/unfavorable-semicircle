"""bytime.py HERE SOUND RECORD : copies of the record at every pitch, by parts of 40 s, delays to 10 ms (first look)"""

import sys; sys.path.insert(0,sys.argv[1]); from snd import *; import search; from scipy.fft import rfft,irfft
search.HOP=100
a=read(sys.argv[2]) if not sys.argv[2].endswith("npy") else np.load(sys.argv[2]).astype(float); b=shift(read(sys.argv[3]),3810.67,0,len(a)); A=search.cq(a,100,268,8192,96); B=search.cq(b,25,96*8,8192,96); A=search.even(A,81); B=search.even(B,81); n=A.shape[1]
P=[(0,n)]+[(i,i+4000) for i in range(0,n-3999,4000)]
for s,e in P:
    Z=A[:,s:e]; N=1<<int(np.ceil(np.log2(2*(e-s)))); FZ=np.conj(rfft(Z,N,axis=1)); FB=rfft(B[:,s:e],N,axis=1); T=[]
    for sh in range(-192,385):
        rr=192+sh+np.arange(0,268); ok=(rr>=0)&(rr<768)
        if ok.sum()<100: continue
        x=irfft((FZ[ok]*FB[rr[ok]]).sum(0),N); k=np.arange(-100,101); far=np.r_[x[200:(e-s)//2],x[-((e-s)//2):-200]]; i=x[k].argmax(); T.append((sh/8,(x[k][i])/far.std(),-k[i]*10))
    T=np.array(T); o=np.argsort(-T[:,1]); u=[]
    for i in o:
        if all(abs(T[i,0]-T[j,0])>.6 for j in u): u.append(i)
        if len(u)==7: break
    print("%4d-%4d s: "%(s/100,e/100)+"; ".join("%+.2f st %.0f (%d ms)"%tuple(T[i]) for i in u))
