"""Does the filter by itself make the edge? And the figure. python -B noise.py FIGURE.png"""
from lib import *; from relock import run; from scipy.signal import welch
z=np.load(W/"H.npz"); g=abs(z["H"])
def filt(x): n=1<<int(np.ceil(np.log2(len(x)))); f=np.fft.rfftfreq(n,1/SR); return np.fft.irfft(np.fft.rfft(x,n)*np.interp(f,z["f"],g,right=0),n)[:len(x)]
w=np.random.default_rng(8).normal(0,.1,200*SR); r=load("RATE")[0][230*SR:].astype(float)
for nm,x in (("MADE BY US white noise",w),("⊕RATE from 230 s",r)): run(nm+", plain",x); run(nm+", through the filter",filt(x))
for k in (1,13,16,32,45): run("⊕BROTHER %d, left, as posted"%k,load(k)[0])
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,(a,b)=plt.subplots(2,1,figsize=(11,8.5),sharex=True); m=(z["f"]>15)&(z["f"]<2700); a.plot(z["f"][m],np.convolve(20*np.log10(g+1e-9),np.ones(9)/9,"same")[m],color="#1f5fa8",lw=1.6); a.set_ylim(-35,18); a.axvline(361,color="#b33",lw=1,ls="--"); a.text(355,-31,"361 Hz",color="#b33",ha="right"); a.set_ylabel("gain, dB"); a.set_title("The filter: ⊕BROTHER 16 compared with the same recording in ⊕RATE, left side",loc="left")
for k in REP: f,p=welch(load(k)[0],SR,nperseg=8192); q=(f>15)&(f<2700); b.plot(f[q],10*np.log10(p[q]),lw=.8,color="#777")
R=load("RATE")[0]; f,p=welch(R,SR,nperseg=8192); q=(f>15)&(f<2700); b.plot(f[q],10*np.log10(p[q]),lw=1.8,color="#d07a00"); b.axvline(361,color="#b33",lw=1,ls="--"); b.set_ylim(-105,-30); b.set_ylabel("loudness, dB per Hz"); b.set_xlabel("pitch, Hz"); b.set_title("Loudness by pitch, left sides: the 11 soundtracks of ⊕BROTHER (gray) and ⊕RATE (orange)",loc="left")
for x in (a,b): x.grid(alpha=.25); x.spines[["top","right"]].set_visible(False)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=110)
