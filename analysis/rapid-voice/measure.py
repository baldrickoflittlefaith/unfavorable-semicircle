"""Step 1. PY -B analysis/rapid-voice/measure.py WORK > analysis/rapid-voice/measure.txt   (after decode.sh)"""
import sys,numpy as np; sys.path.insert(0,"analysis/rapid-voice"); import damage as D
W=sys.argv[1]; SR=44100
a=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float); b=np.fromfile(W+"/rapid-mp4.f32","<f4").reshape(-1,2).astype(float)
n=2**20; A=np.fft.rfft(a[SR:SR+n]); B=np.fft.rfft(b[SR:SR+n,0]); c=np.fft.irfft(A*np.conj(B)); k=int(c.argmax()); k-=n*(k>n//2)
u=a[max(k,0):]; v=b[max(-k,0):]; m=min(len(u),len(v)); u=u[:m]; v=v[:m]; s=slice(SR,49*SR)
print(f"WebM: one channel. MP4: two; loudness of left less right {20*np.log10((v[s,0]-v[s,1]).std()/v[s,0].std()):.1f} dB below the sound; likeness of WebM and MP4 {np.corrcoef(u[s],v[s,0])[0,1]:.4f}, MP4 {-k} samples later, {20*np.log10(u[s].std()/v[s,0].std()):.1f} dB apart")
sm,ss=v[s].mean(1),(v[s,0]-v[s,1])/2; print(f"likeness of the MP4's middle and side {np.corrcoef(sm,ss)[0,1]:.4f}")
print(f"same side in both copies: {np.mean(np.sign(u[s])==np.sign(v[s,0])):.4f}")
x=a[s]
for nm,y in (("WebM",x),("MP4 raised 3.07 dB",b[s,0]*1.424)): print(nm,D.text(D.stats(y)))
mid=np.convolve(np.abs(x)<.5,np.ones(9),"same")>=9; print(f"rests of 9 samples or more between the two heights: {mid.mean()*100:.3f}% of the time")
for t in range(1,49,8): print(t,D.text(D.stats(a[t*SR:(t+8)*SR])))
