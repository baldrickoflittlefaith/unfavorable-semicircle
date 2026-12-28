"""Step 0. Loudness by pitch of each soundtrack (whole), and a spectrogram 0 to 3 kHz. python -B look.py"""
from lib import *; from scipy.signal import welch, spectrogram
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
G=[20,60,100,150,200,250,300,330,350,360,370,380,400,430,500,600,800,1000,1300,1700,2100,2300,2400,2600,3000,5000,10000,15000]
print("dB at Hz  "," ".join("%5d"%g for g in G)); K=REP+["RATE"]; fig,ax=plt.subplots(len(K),2,figsize=(22,3*len(K)))
for j,k in enumerate(K):
    x=load(k)
    for c in (0,1):
        f,p=welch(x[c],SR,nperseg=16384); d=10*np.log10(p+1e-20); print("%4s %s rms %.4f"%(k,"LR"[c],x[c].std())," ".join("%5.0f"%np.median(d[abs(f-g)<max(8,g*.01)]) for g in G))
        f,t,s=spectrogram(x[c],SR,nperseg=2048,noverlap=0); m=f<3000; ax[j,c].imshow(10*np.log10(s[m]+1e-14),aspect="auto",origin="lower",extent=[0,t[-1],0,3000],vmin=-100,vmax=-35); ax[j,c].set_title(f"{k} {'LR'[c]}",fontsize=8)
plt.tight_layout(); plt.savefig(W/"look.png",dpi=60)
