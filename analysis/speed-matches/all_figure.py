"""rate-brother16.png and two MP3s.  python -B all_figure.py RATE.npy    (RATE.npy: rows of all_wave.run for RATE left 0 to 200 s every 0.5 s in BROTHER 16 left)"""
import sys,os,subprocess,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy.signal import resample,spectrogram
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; L=[l.rstrip("\n").split("\t")[4] for l in open(P+"analysis/side-difference/list.tsv")]; Q=1.13197; H=os.path.dirname(os.path.abspath(__file__))+"/"
def rd(s,a,n,r=44100): f=[v for v in L if s in v.split("/")[-1]][0]; return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-t",str(n),"-i",P+f,"-map","0:a:0","-af","pan=mono|c0=c0","-ar",str(r),"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float)
a=rd("RATE.webm",20,10); b=rd("BROTHER 16-9I",25.5189,9); bs=resample(b,int(len(b)*Q))
def out(nm,*p):
    z=[]
    for y in p: y=y-y.mean(); y=.11*y/np.sqrt((y*y).mean()); f=np.minimum(1,np.minimum(np.arange(len(y)),np.arange(len(y))[::-1])/800); z+=[y*f,np.zeros(22050)]
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-","-b:a","96k",H+nm],input=np.concatenate(z).clip(-1,1).astype("f4").tobytes())
n=int(44100*8); out("rate-then-brother16-as-posted.mp3",a[:n],b[:int(n/Q)]); out("rate-then-brother16-slowed-1.132.mp3",a[:n],bs[:n])
plt.rcParams.update({"font.size":12,"figure.facecolor":"#0c0c0c","axes.facecolor":"#0c0c0c","savefig.facecolor":"#0c0c0c","text.color":"#e6e6e6","axes.labelcolor":"#e6e6e6","xtick.color":"#b8b8b8","ytick.color":"#b8b8b8","axes.edgecolor":"#555"})
fig,ax=plt.subplots(3,1,figsize=(11,10.5),gridspec_kw={"height_ratios":[1,1,1.35]})
for x,y,t in ((ax[0],a,"RATE, left, from 0:20"),(ax[1],bs[:len(a)],"BROTHER 16, left, from 0:25.5, slowed 1.132 times by this project")):
    f,s,Z=spectrogram(y,44100,nperseg=2048,noverlap=1700); Z=10*np.log10(Z+1e-14); k=f<2600; x.pcolormesh(s,f[k],Z[k],vmin=Z.max()-60,vmax=Z.max(),cmap="magma",rasterized=True,shading="auto"); x.set_title(t,loc="left"); x.set_ylabel("Pitch, Hz"); x.set_xlim(0,9.9)
ax[1].set_xlabel("Seconds from the start of the excerpt")
r=np.load(sys.argv[1]); k=r[:,1]>.25; x=ax[2]; x.plot(r[k,0],r[k,3],"o",ms=4,color="#4aa3ff"); x.plot(r[~k,0],r[~k,3],"x",ms=6,color="#ff9d3c"); x.set_xlim(0,200); x.set_ylim(0,180); x.set_title("Place in BROTHER 16 of each 0.45 s of RATE: %d of %d found"%(k.sum(),len(k)),loc="left"); x.set_xlabel("Seconds into RATE"); x.set_ylabel("Best match found at,\nseconds into BROTHER 16"); x.grid(alpha=.15); print(k.sum(),len(k),r[:,5].max())
for x in ax:
    for w in ("top","right"): x.spines[w].set_visible(False)
plt.tight_layout(); plt.savefig(H+"rate-brother16.png",dpi=90)
