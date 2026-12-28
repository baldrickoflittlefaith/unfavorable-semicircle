"""python figure.py WORK OUT.png : needs read.npy, lv20700.npy, p2.npy, T2.npy"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); OUT=os.path.abspath(sys.argv[2]); os.chdir(sys.argv[1])
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p; from scipy.signal import spectrogram
r=np.load("read.npy").astype(float); f=p.figure(figsize=(13,9.5)); a=f.add_axes([.06,.60,.92,.35]); t0,t1=150,335; F,T,S=spectrogram(r[t0*44100:t1*44100],44100,nperseg=8192,noverlap=4096); g=F<=2000; q=10*np.log10(S[g]+1); a.imshow(q,origin="lower",aspect="auto",extent=[t0,t1,0,2000],vmin=np.percentile(q,8),vmax=np.percentile(q,99.7),cmap="gray_r"); a.set_xlabel("seconds, sped up 70.56 times"); a.set_ylabel("pitch, Hz"); a.set_title("The slowed layer, read from its code. The middle runs from about 174 to 311 s",loc="left")
for x in (174.2,311): a.axvline(x,color="#d55e00",lw=2)
W=220.5; lv=np.load("lv20700.npy"); q=np.load("p2.npy"); TT=np.load("T2.npy")
for k,(d,c) in enumerate(((0,"fitted here"),(200,"1 s later, not fitted"),(400,"2 s later, not fitted"))):
    r0=q[4]+d; rows=np.arange(int(r0)-30,int(r0)+30); i=(rows[:,None]*W+np.arange(220)).round().astype(int); u=(i-q[0])%W; e=(i-q[0])/W-r0; s=(q[1]+q[2]*e**2*1e-3+q[3]*e**4*1e-6)*np.sin(np.pi*u/110.25); P=np.where(u<110.25,TT[(s%1*16).astype(int)],110)
    for j,(I,n) in enumerate(((lv[i],"measured"),(P,"predicted"))): b=f.add_axes([.06+.31*k,.29-.27*j,.30,.24]); b.imshow(I,cmap="gray",vmin=0 if j==0 else 70,vmax=255 if j==0 else 210,aspect="auto"); b.set_xticks([]); b.set_yticks([]); b.set_title(n+", "+c,fontsize=10,loc="left",pad=3)
p.savefig(OUT,dpi=110)
