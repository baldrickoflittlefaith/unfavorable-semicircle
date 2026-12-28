# Clean LOVE: keep only the times the wave changes sides, 60-1000 Hz, take away the steady hiss, and average the passage
# that comes three times.  usage: python3 -I clean.py LOVE.f32 WORK OUT.mp3      needs scipy, ffmpeg
# The clip: 0-7 s LOVE as it is (quieter) | 7.5-21 s cleaned, from 68.2 s | 21.5-35 s all three passes averaged
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,song
from scipy import signal as sg
SR=44100; x=np.fromfile(sys.argv[1],'f4'); b=song.sides(x,True); sr=11025; y=sg.resample_poly(b,1,4); D=13.6; A=dict(nperseg=1024,noverlap=896)
def S(t0): i=int(round(t0*sr)); return sg.stft(y[i:i+int(D*sr)],sr,**A)
def back(Z,mag):
    f=S(0)[0]; fl=np.median(mag,1,keepdims=True); fl=np.minimum(sg.medfilt(fl[:,0],31)[:,None],fl); g=np.clip((mag/(fl+1e-9)-1.6)/2,0.03,1)
    g=sg.convolve2d(g,np.ones((1,5))/5,'same'); band=((f>150)&(f<1000))+.3*((f>60)&(f<=150)); o=sg.istft(Z/(np.abs(Z)+1e-9)*mag*g*band[:,None],sr,**A)[1]; return o/np.percentile(np.abs(o),99.8)*.7
Z=[S(t)[2] for t in (0.,27.29,68.22)]; one=back(Z[2],np.abs(Z[2])); L=np.stack([np.abs(z) for z in Z]); ok=L.max(1)>.01
avg=np.exp((np.log(L+1e-5)*ok[:,None]).sum(0)/np.maximum(ok.sum(0),1)); three=back(Z[2],avg)
raw=sg.resample_poly(x[int(68.22*SR):int(75.22*SR)]+.35,1,4)*.45; gap=np.zeros(sr//2)
z=np.clip(np.r_[raw,gap,one,gap,three],-1,1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','44100','-c:a','libmp3lame','-b:a','96k',sys.argv[3]],input=z.astype('f4').tobytes(),check=True)
