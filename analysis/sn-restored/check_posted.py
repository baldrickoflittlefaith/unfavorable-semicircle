"""Second check, on the sound as posted. python -B check_posted.py"""
import re, glob, resource, subprocess, numpy as np
resource.setrlimit(resource.RLIMIT_AS,(2900<<20,)*2); from pathlib import Path; P=Path(__file__).resolve().parents[2]; H=Path(__file__).resolve().parent
f=glob.glob(str(P/"stabilitory-newing-BROTHER/⊕ BROTHER 5-*.webm"))[0]; x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","2","-ar","24000","-f","f32le","-"],stdin=subprocess.DEVNULL,capture_output=True).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
T=[float(t) for t in re.findall(r"5:([\d.]+)\(",(H/"sample.txt").read_text())]; F=375.84; w=int(24000/F*6); t=np.arange(.2,.86,.02); C=[]
for s in T:
    z=[]
    for a in t: i=int((s+a)*24000)-w//2; q=(np.arange(i,i+w)/24000-s); z.append((x[i:i+w]*np.hanning(w)*np.exp(-2j*np.pi*4*F*q)).sum())
    z=np.array(z); r=z[(t>.36)&(t<.5)].sum(); C.append((z*np.conj(r)/abs(r)).real/abs(z).max())
C=np.array(C); m=np.median(C,0); print(len(C),"single repeats, as posted; signed strength of 1,503.4 Hz, middle of them, and how many are below zero")
print(" ".join("%.2fs:%+.2f(%d)"%(a,b,n) for a,b,n in zip(t,m,(C<0).sum(0))))
