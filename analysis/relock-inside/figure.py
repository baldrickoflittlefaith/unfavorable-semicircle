"""Drawing and clips.  python -B figure.py WORK RELOCK.webm"""
import sys,subprocess
from across import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p
from scipy.signal import spectrogram
W,f=sys.argv[1:3]; A="analysis/relock-inside/"; R=load(f); y=np.fromfile(W+"/restored.f32","<f4").reshape(-1,2); kept=np.load(W+"/kept.npy")
p.rcParams.update({"font.size":25,"text.color":"#e8e8e8","axes.labelcolor":"#e8e8e8","xtick.color":"#e8e8e8","ytick.color":"#e8e8e8","axes.edgecolor":"#777","axes.facecolor":"#0c0c0c","figure.facecolor":"#0c0c0c","font.family":"DejaVu Sans"})
fig,ax=p.subplots(3,1,figsize=(10,12.6),gridspec_kw={"height_ratios":[1,1,1.35]}); k0=975*61; N=6; a=int(E0+k0*P); n=int(N*P); t=np.arange(n)/SR*1000
ax[0].plot(t,R[a:a+n,0],color="#7fd0ff",lw=2.2)
for j in range(N): ax[0].axvspan(((j+1)*P-G)/SR*1000,(j+1)*P/SR*1000,color="#ff9d3c",alpha=.45,lw=0)
ax[0].set_title("As posted, 16:15. Orange: silence",loc="left",fontsize=27)
i=int(np.searchsorted(kept,k0)); q=int(round(i*(P-G))); m=int(N*(P-G)); 
off=np.cumsum([0]+[int(np.floor(S0+(k+1)*P))-int(np.ceil(E0+k*P))+1 for k in kept])[i]; ax[1].plot(np.arange(m)/SR*1000,y[off:off+m,0],color="#7fd0ff",lw=2.2)
for j in range(1,N): ax[1].axvline(j*(P-G)/SR*1000,color="#ff9d3c",lw=2,ls=(0,(3,3)))
ax[1].set_title("Silences taken out: one wave",loc="left",fontsize=27)
for z in ax[:2]: z.set_xlim(0,n/SR*1000); z.set_ylim(-.3,.85); z.set_yticks([0,.5]); z.set_xticks([0,20,40,60,80])
ax[1].set_xlabel("milliseconds")
fr,tt,Z=spectrogram(y[:,0],SR,nperseg=8192,noverlap=0); u=(fr>=40)&(fr<=1450); Z=10*np.log10(Z[u]+1e-12); ax[2].imshow(Z[::-1],aspect="auto",extent=[0,tt[-1]/60,40,1450],vmin=np.percentile(Z,8),vmax=np.percentile(Z,99.7),cmap="magma"); ax[2].set_yticks([347,693,1040]); ax[2].set_ylabel("hertz"); ax[2].set_xticks(range(0,21,5)); ax[2].set_xlabel("minutes"); ax[2].set_title("The whole restored sound, by pitch",loc="left",fontsize=27)
p.tight_layout(h_pad=.6); p.savefig(A+"restored.png",dpi=100,facecolor="#0c0c0c")
def mp3(out,ss,t,rate): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","2","-ss",str(ss),"-i",W+"/restored.f32"]+(["-t",str(t)] if t else [])+["-af","highpass=f=40,volume=0.25","-ar","22050","-b:a",rate,out],check=True)
mp3(A+"restored-whole.mp3",0,None,"48k"); mp3(A+"restored-9m40.mp3",580,30,"96k"); mp3(A+"restored-18m56.mp3",1136.5,30,"96k")
