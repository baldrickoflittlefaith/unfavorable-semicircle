#!/usr/bin/env python3
"""How much of HARVEST's soundtrack is used more than once? python3 -I harvest_reuse.py HARVEST_8k_mono.s16 OUT.tsv STEP_SECONDS
At 2 kHz, 60-900 Hz. A 1 s sample every STEP seconds is compared (normalised correlation) with every position of the whole file at normal speed, forwards.
Keeps the best place at least 2 s away. sharp = best value within 5-60 ms of the peak divided by the peak: near 1 means a steady tone that fits everywhere, not a copy."""
import sys,numpy as np
R=2000; X=np.memmap(sys.argv[1],np.int16,"r"); n=len(X)//4; Y=np.zeros(n,np.float32)
def bp(x,r): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/r); F[(f<60)|(f>900)]=0; return F
B=1<<22
for a in range(0,n*4,B):   # overlap-free blocks; edges ignored
    x=np.zeros(B); s=np.asarray(X[a:a+B],float); x[:len(s)]=s; F=bp(x,8000)[:B//8+1]; y=np.fft.irfft(F,B//4)/4; m=min(B//4,n-a//4); Y[a//4:a//4+m]=y[:m]
N=1<<20; L=R; hop=N-L; pos=np.arange(int(float(sys.argv[3])/2*R),n-L,int(float(sys.argv[3])*R)); Q=[Y[p:p+L].astype(np.float32) for p in pos]; nq=np.array([np.sqrt((q**2).sum()) for q in Q]); best=np.zeros((len(pos),3)); best[:,1]=-1
ok=np.flatnonzero(nq>np.sqrt(L)*20); print(len(pos),"samples,",len(ok),"loud enough (over 20 of 32768 rms)",flush=True); G=[None]*len(pos)
for i in ok: G[i]=np.conj(np.fft.rfft(Q[i],N)).astype(np.complex64)
for a in range(0,n-L,hop):
    y=Y[a:a+N]; m=len(y)-L+1; F=np.fft.rfft(y,N).astype(np.complex64); c=np.r_[0,np.cumsum(y.astype(float)**2)]; e=np.sqrt(np.maximum(c[L:]-c[:-L],L*100.)).astype(np.float32)
    for i in ok:
        r=np.abs(np.fft.irfft(F*G[i],N)[:m])/e/nq[i]; u,v=max(0,pos[i]-2*R-a),pos[i]+2*R-a
        if v>0 and u<m: r[int(u):int(v)]=0
        k=int(r.argmax())
        if r[k]>best[i,0]: w=np.r_[r[max(0,k-120):max(0,k-10)],r[k+10:k+120]]; best[i]=(r[k],(a+k)/R,w.max()/r[k] if len(w) else 1)
    print(a/R,flush=True) if a//hop%10==0 else None
with open(sys.argv[2],"w") as g:
    print("sample_s\tbest_r\tplace_s\tsharp",file=g)
    for i in ok: print("%.1f\t%.3f\t%.4f\t%.2f"%(pos[i]/R,best[i,0],best[i,1],best[i,2]),file=g)
q=best[ok]
for t in(.5,.6,.7,.8,.9): print("r >= %.1f: %d of %d; and a sharp peak (<0.8): %d"%(t,(q[:,0]>=t).sum(),len(ok),((q[:,0]>=t)&(q[:,2]<.8)).sum()))
