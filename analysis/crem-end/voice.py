"""voice.py : part 1 of CHECKS.txt without the program for speech: where CREM is loud, and where periodic, 1.2 to 40.95 s. Writes voice.tsv (time, loudness in dB, periodicity) beside itself. Run from the project folder"""
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+"/../crem-control"); from distort import load,frames,resample_poly,SR
x=load("one-offs/second-channel/CREM-XCDr5WjuMbw.webm",0,45); nz=np.flatnonzero(np.abs(x)>1e-4); print(f"first sample above 0.0001 at {nz[0]/SR:.3f} s, last at {nz[-1]/SR:.3f} s")
y=resample_poly(x,160,441); F=frames(y,640,320); t=np.arange(len(F))*.02+.02; e=10*np.log10((F**2).mean(1)+1e-12)
w=np.hanning(640); A=np.fft.irfft(np.abs(np.fft.rfft(F*w,1280))**2); v=np.fft.irfft(np.abs(np.fft.rfft(w,1280))**2); r=(A[:,40:229]/v[40:229]/(A[:,:1]/v[0]+1e-20)).max(1)
k=(t>1.2)&(t<40.95); floor=np.percentile(e[k],10); loud=(e>floor+6)&k; per=loud&(r>.5); print(f"pause level {floor:.1f} dB; loud = above {floor+6:.1f} dB. Whole sound: {loud.sum()*.02:.2f} s loud, {per.sum()*.02:.2f} s of it periodic")
g=np.flatnonzero(np.diff(np.r_[0,loud.astype(int),0])).reshape(-1,2)
print("loud stretches from 33 s on, gaps under 0.06 s closed:"); m=[]
for a,b in g:
    if m and a-m[-1][1]<3: m[-1][1]=b
    else: m.append([a,b])
for a,b in m:
    if t[b-1]>33 and b-a>2: print(f"  {t[a]-.02:.2f} to {t[b-1]+.02:.2f} s, {(b-a)*.02:.2f} s, loudest {e[a:b].max()-floor:.0f} dB above the pause level, periodic {per[a:b].mean():.0%}")
for s in np.arange(36,41,.5): q=t>s; print(f"after {s:.1f} s: loud {(loud&q).sum()*.02:.2f} s, periodic {(per&q).sum()*.02:.2f} s")
np.savetxt(H+"/voice.tsv",np.c_[t,e-floor,r][t<42],fmt="%.2f\t%.1f\t%.2f",header=f"seconds\tdB above the pause level\tperiodicity",comments="")
