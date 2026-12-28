#!/usr/bin/env python3
"""Check single matches from trace.py. python3 -I confirm.py noise.pkl CAB_FOLDER FILES.tsv 'name part|channel|sound|speed|time' ...
Cuts the sound into 5 equal pieces and correlates each at the place it should be (+-4 ms), against the best it reaches anywhere within 5 s: a real copy has nearly all pieces matching in place."""
import sys,os,glob,pickle,subprocess,time,numpy as np
R=4000
def res(x,sr,to=R):
    m=int(len(x)*to/sr); F=np.fft.rfft(x); k=m//2+1; G=np.zeros(k,complex); G[:min(k,len(F))]=F[:k]; return np.fft.irfft(G,m)*m/len(x)
def bp(x): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<100)|(f>1900)]=0; return np.fft.irfft(F,len(x))
def cut(x,s=1.5):
    n=int(s*R); x=x[:15*R]; 
    if len(x)<=n: return x
    c=np.concatenate([[0],np.cumsum(x*x)]); j=int((c[n:]-c[:-n]).argmax()); return x[j:j+n]
T=[]; seen=set()
for k,o in pickle.load(open(sys.argv[1],"rb")).items():
    if o["seasons"][0] in(12,15) : T.append(("s%d_%s"%(o["seasons"][0],k[:6]),cut(bp(res(o["a"][:,0].astype(float),o["sr"])))))
for n in(0,34,35,18,31,2,13,6,3,14,5,21,1,20,48,62,22,7,19):
    f=glob.glob(sys.argv[2]+"/* %d - *.mp4"%n)[0]; x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(R),"-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); T.append(("CAB%d"%n,cut(bp(x))))
T=dict(T); L=[l.rstrip("\n").split("\t") for l in open(sys.argv[3])]
for j in sys.argv[4:]:
    q,ch,n,sp,at=j.split("|"); p,c,_=[l for l in L if q in l[0]][0]; sp=float(sp); x=np.memmap(p,np.int16,"r").reshape(-1,int(c))[:,int(ch)]; t=T[n]; u=bp(res(t,R*sp)) if sp!=1 else t; k=int(float(at)*R); a=max(0,k-5*R); y=bp(np.asarray(x[a:k+len(u)+5*R],float)); o=[]; m=len(u)//5
    for i in range(5):
        w=u[i*m:(i+1)*m]; w=w-w.mean(); N=1<<18; r=np.fft.irfft(np.fft.rfft(y,N)*np.conj(np.fft.rfft(w,N)),N)[:len(y)-m]; cs=np.concatenate([[0],np.cumsum(y*y)]); e=np.sqrt((cs[m:]-cs[:-m])[:len(r)]*(w@w)+1e-9); r=np.abs(r)/np.maximum(e,e.max()*.02); z=k-a+i*m; o.append("%.2f/%.2f"%(r[max(0,z-16):z+17].max(),r.max()))
    print(j,"in place / best nearby:",*o)
