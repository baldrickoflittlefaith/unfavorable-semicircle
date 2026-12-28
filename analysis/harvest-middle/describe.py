"""The middle in numbers. Run in WORK (needs read.npy)."""
import numpy as np; r=np.load("read.npy").astype(float); SR=44100; a,b=174,312; x=r[a*SR:b*SR]; n=np.arange(len(x))
z=x*np.exp(-2j*np.pi*200*n/SR); H=2205; Z=z[:len(z)//H*H].reshape(-1,H).mean(1)*2; t=a+(np.arange(len(Z))+.5)*H/SR; M=np.abs(Z)     # 20 per s, whole periods of 200 Hz
on=M>2500; print("share on",on.mean(),"median on %.0f off %.0f"%(np.median(M[on]),np.median(M[~on])))
ph=np.unwrap(np.angle(Z[on])*2)/2; tt=t[on]; m=(tt>180)&(tt<308); c=np.polyfit(tt[m],ph[m],1); print("frequency 200 %+.6f Hz; phase scatter %.2f rad"%(c[0]/2/np.pi,np.std(ph[m]-np.polyval(c,tt[m]))))
# switching period
s=on.astype(float); s=M-M.mean(); F=np.abs(np.fft.rfft(s*np.hanning(len(s)),1<<16)); f=np.fft.rfftfreq(1<<16,.05); k=np.argsort(-F[(f>.05)])[:1]; pk=f[f>.05]; print("loudness of 200 Hz repeats at Hz:",[ (round(pk[q],3),round(F[f>.05][q]/F.max(),2)) for q in [i for i in range(1,len(pk)-1) if F[f>.05][i]>max(F[f>.05][i-1],F[f>.05][i+1])and F[f>.05][i]>.35*F.max()]][:12])
# first and last sign of the tone
for w in range(168,182): 
    y=r[w*SR:(w+1)*SR]; print(w,"%.0f"%np.abs((y*np.exp(-2j*np.pi*200*np.arange(SR)/SR)).mean()*2),end=" | ")
print()
for w in range(300,318): y=r[w*SR:(w+1)*SR]; print(w,"%.0f"%np.abs((y*np.exp(-2j*np.pi*200*np.arange(SR)/SR)).mean()*2),end=" | ")
print()
# noisy stretches: power 2-3.5 kHz per 0.25 s
W=SR//4; Y=np.abs(np.fft.rfft(x[:len(x)//W*W].reshape(-1,W)*np.hanning(W),axis=1))**2; fr=np.fft.rfftfreq(W,1/SR); hp=10*np.log10(Y[:,(fr>1850)&(fr<3700)].mean(1)); g=np.convolve(np.pad(hp,4,mode="edge"),np.ones(9)/9,"valid"); th=np.percentile(g,55)+0; q=g>(np.percentile(g,10)+np.percentile(g,95))/2; e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); print("noisy stretches, s:",[(a+e[i]/4,a+e[i+1]/4) for i in range(0,len(e),2) if e[i+1]-e[i]>=6]); print("levels dB",np.percentile(g,[10,50,95]))
N=x[int((275-a)*SR):int((281-a)*SR)]; P=np.abs(np.fft.rfft(N[:SR*6].reshape(-1,SR//2)*np.hanning(SR//2),axis=1)**2).mean(0); f=np.arange(len(P))*2; med=np.array([np.median(P[max(0,i-60):i+60]) for i in range(len(P))]); l=[(int(f[i]),round(10*np.log10(P[i]/med[i]),1)) for i in range(5,len(P)-5) if P[i]==P[i-5:i+6].max() and P[i]>5*med[i]]; print("lines in 275-281 s:",sorted(l,key=lambda v:-v[1])[:30])
