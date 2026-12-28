import numpy as np
from scipy.signal import resample_poly
z=np.load("sides.npz");M=((z["L"].astype(float)+z["R"])/2)[:,1024:-1024];R=44100
# quiet pieces of 0.1 s: loudness 420-1200 Hz at most 1.6 x the sound's lowest
X=np.stack([resample_poly(m,1,10) for m in M]);r=4410;h=441;w=np.hanning(h);f=np.fft.rfftfreq(h,1/r);n=X.shape[1]//220-1
S=np.abs(np.fft.rfft(np.stack([[x[i*220:i*220+h] for i in range(n)] for x in X])*w))**2
bands=[(20,45),(45,75),(75,110),(110,150),(150,200),(200,400),(420,480),(480,600),(600,750),(750,900),(900,1050),(1050,1200),(1200,1600)]
B=np.stack([S[...,(f>=a)&(f<b)].sum(-1) for a,b in bands],-1);v=B[...,7:11].sum(-1);q=v<np.quantile(v,.1)*2.0
print("quiet frames per sound min/median",q.sum(1).min(),np.median(q.sum(1)))
A=np.full((2,100,len(bands)),np.nan)
for j in range(100):
    k=np.flatnonzero(q[j])
    if len(k)<8:continue
    for hh in(0,1):kk=k[:len(k)//2] if hh==0 else k[len(k)//2:];A[hh,j]=10*np.log10(B[j,kk].mean(0))
ok=~np.isnan(A[0,:,0]);print("sounds with a usable floor",ok.sum())
known=[36,45,51,52,95,26,71,48,6,1];tj=list(zip(known[:-1],known[1:]))+[(11,47),(56,64)]
for b,(lo,hi) in enumerate(bands):
    x,y=A[0,ok,b],A[1,ok,b];c=np.corrcoef(x,y)[0,1];d=[abs(A[1,a-1,b]-A[0,c_-1,b]) for a,c_ in tj];d=[u for u in d if u==u]
    alld=np.abs(A[1,ok,b][:,None]-A[0,ok,b][None]);print(f"{lo}-{hi} Hz: spread between sounds {x.std():.2f} dB, first half against second half of the same sound: correlation {c:.2f}; typical step at known tuning joins {np.median(d):.2f} dB, any two sounds {np.median(alld):.2f}")
np.save("floor.npy",A)
