"""The damage of RAPID and its measures. Sound is 44,100 a second, one channel."""
import subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,resample_poly
SR=44100; EDGE=np.geomspace(80,6000,13); BL=2205
def bands(x,edge=EDGE):
    f=np.fft.rfftfreq(8192,1/SR); w=np.hanning(8192); P=np.mean([np.abs(np.fft.rfft(x[i:i+8192]*w))**2 for i in range(0,len(x)-8192,4096)],0); return 10*np.log10(np.array([P[(f>=a)&(f<b)].mean() for a,b in zip(edge,edge[1:])])/P[(f>=25)&(f<78)].mean())
def jumps(x):
    """changes of side; a side counts when the wave is past 0.3"""
    g=np.where(x>.3,1,np.where(x<-.3,-1,0)); i=np.flatnonzero(g); return i[1:][np.diff(g[i])!=0]
def stats(x):
    j=jumps(x); n=len(x)//BL; c=np.histogram(j,n,(0,n*BL))[0]*20.; return dict(high=np.mean(np.abs(x)>.8),rate=len(j)/len(x)*SR,q=np.quantile(c,(.1,.5,.9)),band=bands(x))
def text(s): return f"above 0.8: {s['high']:.3f} | jumps a second {s['rate']:.0f}; 10, 50, 90% of blocks {np.round(s['q']).astype(int).tolist()} | bands from 80 to 6,000 Hz, dB against 25-78 Hz {np.round(s['band'],1).tolist()}"
def coder(x,kind="libvorbis",rate="80k"):
    o=(["-c:a","libvorbis","-b:a",rate,"-f","ogg"] if kind=="libvorbis" else ["-c:a","aac","-b:a",rate,"-f","adts"]); r=lambda c,i:subprocess.run(["ffmpeg","-nostdin","-v","error",*c],input=i,capture_output=True).stdout
    e=r(["-f","f32le","-ar","44100","-ac","1","-i","pipe:0",*o,"pipe:1"],x.astype("<f4").tobytes()); y=np.frombuffer(r(["-i","pipe:0","-f","f32le","pipe:1"],e),"<f4").astype(float); y=np.pad(y,(0,max(0,len(x)-len(y)))); return y[:len(x)]
def mp3(x,rate="64k"):
    r=lambda c,i:subprocess.run(["ffmpeg","-nostdin","-v","error",*c],input=i,capture_output=True).stdout
    e=r(["-f","f32le","-ar","44100","-ac","1","-i","pipe:0","-c:a","libmp3lame","-b:a",rate,"-f","mp3","pipe:1"],x.astype("<f4").tobytes()); y=np.frombuffer(r(["-f","mp3","-i","pipe:0","-f","f32le","pipe:1"],e),"<f4").astype(float); return np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)]
def rumble(n,rng,shape):
    """chance noise with RAPID's own spectrum below 80 Hz (shape: frequencies, level)"""
    f=np.fft.rfftfreq(n,1/SR); a=np.interp(f,shape[0],shape[1],0,0); y=np.fft.irfft(a*(rng.normal(size=len(f))+1j*rng.normal(size=len(f))),n); return y/y.std()
