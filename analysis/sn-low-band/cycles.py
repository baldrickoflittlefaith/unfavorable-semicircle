"""The cycles of 1/375.7 s in ⊕BROTHER 5 R and 4 R. python -B cycles.py"""
from passage import *
def cyc(k,c,t0,L):
    x=load(k)[c][int(t0*SR):int((t0+L)*SR)].astype(float); n=len(x); ff=np.fft.rfftfreq(n,1/SR); X=np.fft.rfft(x-x.mean())*np.interp(ff,f,inv); y=np.fft.irfft(X,n)
    Z_=abs(np.fft.rfft(y*np.hanning(n),Q*8)); d=SR/(Q*8); fr=np.arange(360,390,.005); s=sum(np.log(np.interp(fr*m,np.arange(len(Z_))*d,Z_)) for m in (1,2,3,4)); F=fr[s.argmax()]
    m=int(L*F)-2; u=(np.arange(m)[:,None]+np.arange(32)[None]/32)/F*SR; return F,np.interp(u.ravel(),np.arange(n),y).reshape(m,32)
S={}
for k,t0,L in ((5,61,8),(5,71,8),(5,100,6),(4,39,8)):
    F,C=cyc(k,1,t0,L); D=C-C.mean(0); U,s,V=np.linalg.svd(D,full_matrices=False); e=s**2/(s**2).sum(); h=U[:,0]*s[0]; h=h-h.mean(); a=np.array([np.corrcoef(h[:-q],h[q:])[0,1] for q in range(1,1200)]); top=[]; b=a.copy(); b[:20]=-1
    for _ in range(6): i=b.argmax(); top.append("%d:%.2f"%(i+1,b[i])); b[max(0,i-3):i+4]=-1
    S[(k,t0)]=D; print("%d R %d s  F %.3f a second  semitones under 44,100 (one cycle one value) %.3f  shares of the shapes"%(k,t0,F,12*np.log2(44100/F)),np.round(e[:6],2)," mean shape over change %.2f"%(C.mean(0).std()/D.std()),"\n   heights return after cycles",*top)
A=S[(5,61)]; 
for q in ((5,71),(5,100),(4,39)):
    B=S[q]; w=300; best=max(((np.corrcoef(A[i:i+w].ravel(),B[j:j+w].ravel())[0,1],i,j) for i in range(0,1) for j in range(len(B)-w))); back=max(np.corrcoef(A[:w][::-1].ravel(),B[j:j+w].ravel())[0,1] for j in range(len(B)-w)); print("5 R 61 s, 300 cycles, in",q,"best %.3f at cycle %d; cycles in reverse order %.3f"%(best[0],best[2],back))
