import subprocess,numpy as np,sys
from scipy.signal import spectrogram
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f="archive-org/unfavorablesemicircle_201912/youtube2/FOND 0-3a9LSIXuKNc.webm"
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-map","0:a","-ar","11025","-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,2)
print(len(x)/11025,"s; rms L R",x.std(0),"mean",x.mean(0),"corr",np.corrcoef(x.T)[0,1])
fig,a=plt.subplots(3,1,figsize=(14,11))
for c in (0,1):
    F,T,P=spectrogram(x[:,c],11025,nperseg=2048,noverlap=0); a[c].pcolormesh(T,F,10*np.log10(P+1e-12),vmin=-100,vmax=-30); a[c].set_title("LR"[c])
    print("LR"[c],"share of power below 50 Hz",round(P[F<50].sum()/P.sum(),3))
n=len(x)//1102; a[2].plot(np.arange(n)/10,np.abs(x[:n*1102].reshape(n,1102,2)).max(1)); a[2].legend("LR"); plt.tight_layout(); plt.savefig(sys.argv[1])
