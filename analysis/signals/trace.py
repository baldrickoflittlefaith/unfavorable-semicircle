#!/usr/bin/env python3
"""Look for the CAB sounds and season 12, 15 noises inside the long soundtracks. python3 -I trace.py noise.pkl CAB_FOLDER OUT.tsv SECONDS SHARD/OF FILES.tsv [name part ...]
FILES.tsv: 4 kHz s16 path, channels, source. Normalised cross-correlation (100-1900 Hz) of the loudest 1.5 s of each sound at speeds 1, .5, 2, .25 (1 and .5 only in files over an hour). Appends the best place per file, sound, speed."""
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
N=1<<18; B=[]
for n,t in T:
    for sp in(1,.5,2,.25):
        u=t[::-1] if sp<0 else bp(res(t,R*abs(sp))) if sp!=1 else t
        u=u-u.mean()
        if len(u)>300 and u.std()>0: B.append((n,sp,len(u),np.conj(np.fft.rfft(u/np.sqrt((u*u).sum()),N)).astype(np.complex64)))
Lm=max(b[2] for b in B); step=N-Lm; tend=time.time()+float(sys.argv[4]); a,b=map(int,sys.argv[5].split("/")); done=set()
for g in glob.glob(sys.argv[3]+"*"): done|={l.split("\t")[0] for l in open(g) if l.startswith("#")}
out=open("%s.%d"%(sys.argv[3],a),"a"); L=[l.rstrip("\n").split("\t") for l in open(sys.argv[6])]
jobs=[(p,int(c),ch,p.rsplit("/",1)[1][:-4]) for p,c,_ in L for ch in range(int(c))]
for i,(p,c,ch,nm) in enumerate(jobs):
    if i%b!=a or (sys.argv[7:] and not any(q in nm for q in sys.argv[7:])): continue
    x=np.memmap(p,np.int16,"r").reshape(-1,c)[:,ch]; best={}
    for s in range(0,len(x),step):
        key="#%s:%d:%d"%(nm,ch,s)
        if key in done: continue
        if time.time()>tend: print("more"); sys.exit()
        y=np.asarray(x[s:s+N],float)/32768
        if len(y)<3000 or y.std()<1e-4: out.write(key+"\t\n"); continue
        y=bp(y); Y=np.fft.rfft(y.astype(np.float32),N); cs=np.concatenate([[0],np.cumsum(y*y)]); fl=cs[-1]/len(y)*.02; W={}; rows=[]
        for n,sp,m,U in B:
            if m>=len(y) or (len(x)>3600*R and sp not in(1,.5)): continue
            if m not in W: W[m]=np.sqrt((cs[m:]-cs[:-m])+fl*m)
            q=np.abs(np.fft.irfft(Y*U,N)[:len(y)-m+1])/W[m]; k=int(q.argmax()); rows.append((float(q[k]),n,sp,s+k))
        rows.sort(reverse=True); out.write("".join("%s\t%d\t%.3f\t%s\t%s\t%.2f\n"%(nm,ch,q,n,sp,k/R) for q,n,sp,k in rows[:6])); out.write(key+"\t\n"); out.flush()
print("done")
