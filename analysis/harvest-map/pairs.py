"""1a: every 8 s block against every other, forwards and backwards. python pairs.py WORK HALF(0|1)   -> WORK/pairsHALF.npy: block, block, shift s, score, backwards score"""
import sys,numpy as np; from scipy.fft import rfft,irfft; from scipy.ndimage import uniform_filter1d
W,h=sys.argv[1],int(sys.argv[2]); x=np.fromfile(W+"/h1.f32",np.float32); n=8000; F=16384; K=len(x)//n; X=x[:K*n].reshape(K,n); e=X.std(1); ok=np.flatnonzero(e>.02*np.median(e))
f=np.fft.rfftfreq(n,1e-3); S=rfft(X-X.mean(1,keepdims=True),axis=1); P=uniform_filter1d(abs(S)**2,33,axis=1); S/=np.sqrt(P+1e-3); S[:,(f<60)|(f>450)]=0; Y=irfft(S,n,axis=1); Y/=np.linalg.norm(Y,axis=1,keepdims=True)+1e-9
G=rfft(Y,F,axis=1).astype(np.complex64); o=[]; top=0
for a in ok[h::2]:
    js=ok[ok>a]
    for i in range(0,len(js),64):
        j=js[i:i+64]; c=abs(irfft(G[j]*np.conj(G[a]),F,axis=1)); k=c.argmax(1); v=c[np.arange(len(j)),k]; b=abs(irfft(G[j]*G[a],F,axis=1)).max(1); lag=np.where(k>F//2,k-F,k)
        for q in np.flatnonzero((v>.06)|(b>.06)): o.append((a,j[q],(j[q]-a)*8+lag[q]/1000,v[q],b[q]))
np.save(W+"/pairs%d.npy"%h,np.array(o)); print(len(ok),"loud blocks of",K,"; kept",len(o))
