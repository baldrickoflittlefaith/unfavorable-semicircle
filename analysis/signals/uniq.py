#!/usr/bin/env python3
"""Group files with the same soundtrack. python3 -I uniq.py FILES.tsv OUT.tsv   (tsv: duration, channels, path)
Fingerprint: 40 s of 2 kHz mono from 5, 45 and 85 % of the length; same if all three correlate >0.9 within 0.25 s. Keeps files over 60 s."""
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; L=[(float(a),b.strip(","),c) for a,b,c in L if a and b.strip(",") and float(a)>60]; L.sort(key=lambda t:t[2])
def fp(t):
    r=[]
    for q in(.05,.45,.85):
        x=np.frombuffer(subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(q*t[0]),"-t","10","-i",t[2],"-map","0:a:0","-ac","1","-ar","2000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
        x=np.pad(x,(0,max(0,20000-len(x))))[:20000]; x=x-x.mean(); F=np.fft.rfft(x,1<<16); F[:100]=0; r.append(F/(np.sqrt((np.abs(F)**2).mean())+1e-9))
    return r
with ThreadPoolExecutor(2) as p: Fp=list(p.map(fp,L))
reps=[]; out=open(sys.argv[2],"w")
for t,f in zip(L,Fp):
    for k,(u,g,m) in enumerate(reps):
        if abs(u[0]-t[0])<60 and u[1]==t[1] and all((lambda c:max(c[:500].max(),c[-500:].max()))(np.abs(np.fft.irfft(a*np.conj(b),1<<16)))>.9 for a,b in zip(f,g)): m.append(t); break
    else: reps.append((t,f,[t]))
for u,g,m in reps: out.write("\t".join([str(u[0]),u[1],u[2],str(len(m)),";".join(x[2].rsplit("/",1)[1] for x in m)])+"\n")
print(len(L),"files",len(reps),"different soundtracks",sum(u[0] for u,_,_ in reps)/3600,"h")
