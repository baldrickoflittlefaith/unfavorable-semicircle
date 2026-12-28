import numpy as np
from scipy import signal
S=__import__("os").environ["B49999"]+"/"; a=np.memmap(S+"a.f32","<f4").reshape(-1,2); sr=44100; b=np.load(S+"b4410.npy",mmap_mode="r"); D=10
B=((60,150),(150,300),(300,500),(500,750),(750,1050),(1200,1600),(1800,2200),(2500,4000)); print("t  offset L, R | clipped share L | coherence L-R per band",B,"| best lag (ms), likeness 100-1000 Hz within 2 s")
rows=[]
for T in range(0,1320,D):
    x=np.array(a[T*sr:(T+D)*sr],float); f,c=signal.coherence(x[:,0],x[:,1],sr,nperseg=8192); q=[c[(f>=l)&(f<h)].mean() for l,h in B]
    s=max(T*4410,8820); s=min(s,b.shape[1]-D*4410-8820); u=np.array(b[1,s:s+D*4410],float); v=np.array(b[0,s-8820:s+D*4410+8820],float); k=signal.correlate(v,u,"valid",method="fft"); e=np.sqrt(np.maximum(np.r_[0,np.cumsum(v*v)][len(u):]-np.r_[0,np.cumsum(v*v)][:-len(u)],1e-9))*np.linalg.norm(u); k=k/e; i=np.abs(k).argmax()
    rows.append([T,x[:,0].mean(),x[:,1].mean(),(np.abs(x[:,0])>.93).mean(),*q,(i-8820)/4.41,k[i]])
r=np.array(rows); np.savetxt(S+"left.txt",r,fmt="%.3f")
for z in r[::4]: print("%4d %.2f %.2f | %.2f |"%tuple(z[:4])," ".join("%.2f"%y for y in z[4:12]),"| %.2f %.2f"%tuple(z[12:]))
print("medians",np.round(np.median(r[:,1:],0),3)); l=np.abs(r[:,12])<1; print("best lag within 1 ms in",l.sum(),"of",len(r),"; likeness there median",np.median(r[l,13]))
