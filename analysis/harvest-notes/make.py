"""5: picture and sounds. python make.py copies.npz WORK   -> notes.png, harvest-average-of-seven.mp3, harvest-notes-as-plain-tones-made-by-us.mp3
Time 0 = start of the 29 s section (3.5 s in the copies)."""
import sys,subprocess,wave,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
z=np.load(sys.argv[1]); S,g,p=z["S"].astype(float),z["gain"],z["priv"]; R=44100; w=g/p**2; M=(w[:,None]*S).sum(0)/(w*g).sum(); M=M[int(3.5*R):int(32.5*R)]
F=np.fft.rfft(M); f=np.fft.rfftfreq(len(M),1/R); 
for m in range(625,5000,625): F[abs(f-m)<4]=0
F[(f<25)|(f>5000)]=0; M=np.fft.irfft(F,len(M))
from lines import NOTES
LV=[-13.7,-10.2,-12.3,-11.2,-10.6,-9.2,-10.9,-9.6,-13.7,-10.9,-9.6]; y=np.zeros(29*R); 
for (a,b,c),l in zip(NOTES,LV):
    i,j=int((a-3.5)*R),min(int((b-3.5)*R),len(y)); t=np.arange(j-i)/R; e=np.minimum(1,np.minimum(t,t[-1]-t)/.03); y[i:j]+=e*10**(l/20)*np.sin(2*np.pi*c*t)
def mp3(x,name,title,cm):
    q=wave.open(sys.argv[2]+"/t.wav","wb"); q.setnchannels(1); q.setsampwidth(2); q.setframerate(R); q.writeframes((x/abs(x).max()*.85*32767).astype("<i2").tobytes()); q.close(); subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",sys.argv[2]+"/t.wav","-b:a","160k","-metadata","title="+title,"-metadata","comment="+cm,name],check=True)
mp3(M,"harvest-average-of-seven.mp3","HARVEST: seven copies averaged","From the video's own sound. The 625 Hz buzz and its multiples were cut out.")
mp3(y,"harvest-notes-as-plain-tones-made-by-us.mp3","MADE BY US: the notes found in HARVEST, as plain tones","Not from the video. Steady tones at the measured pitches; slides left out. The three lowest need headphones.")
n=int(.35*R); h=int(.03*R); W=np.hanning(n); P=np.array([np.abs(np.fft.rfft(np.pad(M,n//2)[i:i+n]*W,4*n))[:int(1100*4*n/R)]**2 for i in range(0,len(M),h)]).T; f=np.arange(len(P))*R/4/n; T=np.arange(P.shape[1])*h/R; c=25*2**(np.arange(0,5.3,1/36)); Q=10*np.log10(np.array([P[max(1,np.searchsorted(f,q*2**(-1/72))):np.searchsorted(f,q*2**(1/72))+1].mean(0) for q in c])); Q-=np.median(Q,1,keepdims=True)*.6
fig,ax=plt.subplots(2,1,figsize=(13,10),sharex=True); tk=[30,50,100,200,300,500,900]
for k,x in enumerate(ax):
    x.pcolormesh(T,c,Q,cmap="gray_r",vmin=np.percentile(Q,35),vmax=np.percentile(Q,99.8),shading="nearest",rasterized=True); x.set_yscale("log"); x.set_yticks(tk); x.set_yticklabels(tk); x.minorticks_off(); x.set_ylabel("Pitch, Hz"); x.set_ylim(25,950)
for i,(a,b,q) in enumerate(NOTES): 
    a,b=a-3.5,min(b-3.5,29); ax[1].plot([a+.05,b-.05],[q,q],color="#d1410c",lw=2.5); ax[1].text((a+b)/2,q*1.11,"%d: %.0f Hz"%(i+1,q),color="#d1410c",ha="center",va="bottom",fontsize=10,weight="bold",bbox=dict(fc="white",ec="none",alpha=.8,pad=1))
ax[0].set_title("Seven copies averaged",loc="left"); ax[1].set_title("The same, with the eleven notes marked",loc="left"); ax[1].set_xlabel("Seconds into the section"); plt.tight_layout(); plt.savefig("notes.png",dpi=95)
