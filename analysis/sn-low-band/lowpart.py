"""The passages of ⊕BROTHER 1 that hold only sound under 200 Hz: pitch profile, picture. python -B lowpart.py"""
from lib import *; from scipy.signal import spectrogram,welch
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
x=load(1); fig,ax=plt.subplots(4,1,figsize=(20,16))
for j,(a,b) in enumerate(((72,82),(88,98))):
    y=x[0][a*SR:b*SR]; f,t,s=spectrogram(y,SR,nperseg=4096,noverlap=3072); m=f<700; ax[2*j].imshow(10*np.log10(s[m]+1e-12),aspect="auto",origin="lower",extent=[a,b,0,700],vmin=-90,vmax=-30); q=(y[int(4*SR):int(4.3*SR)]); ax[2*j+1].plot(a+4+np.arange(len(q))/SR,q,lw=.8)
    for c in (0,1):
        f,p=welch(x[c][(a+3)*SR:(a+6)*SR],SR,nperseg=16384); print(a,"LR"[c]," ".join("%d:%.0f"%(g,10*np.log10(np.median(p[(f>g-6)&(f<g+6)])+1e-20)) for g in range(10,700,20)))
plt.tight_layout(); plt.savefig(W/"lowpart.png",dpi=55)
