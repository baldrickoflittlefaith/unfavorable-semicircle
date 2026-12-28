"""Pictures and sound excerpts of three samples shared at another speed.  python -B all_samples.py"""
import os,subprocess,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from scipy.signal import resample,butter,sosfiltfilt,correlate
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; L=[l.rstrip("\n").split("\t")[4] for l in open(P+"analysis/side-difference/list.tsv")]; H=os.path.dirname(os.path.abspath(__file__))+"/"; R=44100
def rd(s,c,a,n): f=[v for v in L if s in v.split("/")[-1]][0]; return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-t",str(n),"-i",P+f,"-map","0:a:0","-af","pan=mono|c0=c%d"%c,"-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float)
def out(nm,*p):
    z=[]
    for k in range(4):
        for y in p: y=y-y.mean(); y=.11*y/np.sqrt((y*y).mean()); f=np.minimum(1,np.minimum(np.arange(len(y)),np.arange(len(y))[::-1])/200); z+=[y*f,np.zeros(int(R*.35))]
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-","-b:a","96k",H+nm],input=np.concatenate(z).clip(-1,1).astype("f4").tobytes())
C=[("RATE.webm",0,211.10,.30,"BELT 12.mp4",0,352.701,1.0595,"RATE, left, 3:31.10","BELT 12, left, 5:52.70","rate-then-belt12"),
   ("BELT 19.mp4",1,18.55,.45,"BELT 12.mp4",1,336.918,1.0597,"BELT 19, right, 0:18.55","BELT 12, right, 5:36.92","belt19-then-belt12"),
   ("BELT 12.mp4",1,300.80,.25,"BROTHER 16-9I",1,1.7315,1.0762,"BELT 12, right, 5:00.80","BROTHER 16, right, 0:01.73","belt12-then-brother16")]
plt.rcParams.update({"font.size":12,"figure.facecolor":"#0c0c0c","axes.facecolor":"#0c0c0c","savefig.facecolor":"#0c0c0c","text.color":"#e6e6e6","axes.labelcolor":"#e6e6e6","xtick.color":"#b8b8b8","ytick.color":"#b8b8b8","axes.edgecolor":"#555"})
fig,ax=plt.subplots(3,1,figsize=(11,9)); sos=butter(4,[100,1500],"band",fs=R,output="sos")
for x,(s,c,t,n,g,d,u,q,na,nb,nm) in zip(ax,C):
    a=rd(s,c,t,n); m=.05; b=rd(g,d,u-m,n/q+2*m); bs=resample(b,int(len(b)*q)); fa=sosfiltfilt(sos,a); fb=sosfiltfilt(sos,bs)
    r=np.array([np.corrcoef(fa,fb[i:i+len(fa)])[0,1] for i in range(len(fb)-len(fa))]); i=r.argmax(); print(nm,"plain wave, 100 to 1,500 Hz: likeness %.2f, place %.4f s, over %.2f s"%(r[i],u-m+i/R/q,n))
    w=bs[i:i+len(fa)]; j=int(i/q); out(nm+"-as-posted.mp3",a,b[j:j+int(len(a)/q)]); out(nm+"-slowed-%.3f.mp3"%q,a,w)
    T=np.arange(len(fa))/R*1000; k=(T>=.3*T[-1])&(T<=.3*T[-1]+70); f=lambda y:y/np.abs(y[k]).max()
    x.plot(T[k],f(fa)[k],color="#4aa3ff",lw=1.8,label=na); x.plot(T[k],f(fb[i:i+len(fa)])[k],color="#ff9d3c",lw=1.1,label=nb+", slowed %.3f times"%q); x.set_ylim(-1.2,1.75); x.set_yticks([]); x.legend(loc="upper left",ncol=2,frameon=False); x.set_ylabel("Wave"); x.set_xlim(T[k][0],T[k][-1])
    for z in ("top","right"): x.spines[z].set_visible(False)
ax[2].set_xlabel("Thousandths of a second from the start of the excerpt"); plt.tight_layout(); plt.savefig(H+"shared-samples.png",dpi=90)
