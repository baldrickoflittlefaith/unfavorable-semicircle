"""Shared: decode a soundtrack to 44.1 kHz stereo float, make spectrogram pictures."""
import subprocess, sys, os, numpy as np
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
SR=44100
DISTINCT=[0,1,2,4,5,6,9,14,15,16,18,19]   # one video for each different BELT soundtrack
def path(n): return f'{ROOT}/stabilitory-newing-BELT/⊕BELT {n}.mp4'
def decode(p,sr=SR,secs=371):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-ac','2','-ar',str(sr),'-t',str(secs),'-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.float32).reshape(-1,2)
def belt(n,work):
    """BELT n as (samples,2) float; kept as 16-bit at gain 0.9 in the work folder."""
    f=f'{work}/{n}.npy'
    if not os.path.exists(f): np.save(f,np.round(np.clip(decode(path(n))*0.9,-1,1)*32767).astype(np.int16))
    return np.load(f,mmap_mode='r')
def f32(a): return np.asarray(a,np.float32)/(32767*0.9)
def spec(x,n,hop):
    w=np.hanning(n).astype(np.float32); k=(len(x)-n)//hop+1
    out=np.empty((k,n//2+1),np.float32)
    for i in range(0,k,512):
        ix=np.arange(i,min(k,i+512))[:,None]*hop+np.arange(n)
        out[i:i+512]=np.abs(np.fft.rfft(x[ix]*w,axis=1))
    return out
