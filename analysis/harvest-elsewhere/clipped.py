"""How overloaded each sound is: share of time within 15% of the level that the loudest 5% reach, in 30 s pieces with sound (a sine 35%, plain noise 9%, two-level wave near 100%). python clipped.py > clipped.txt"""
from lib import *
def dec(f,a=0,d=None): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ss",str(a)]+(["-t",str(d)] if d else [])+["-map","0:a:0","-af","pan=mono|c0=c0","-ar","8820","-f","f32le","-"],capture_output=True).stdout,np.float32)
def share(x): 
    o=[]
    for i in range(0,max(1,len(x)-8820*5),8820*30): s=np.abs(x[i:i+8820*30]); t=np.quantile(s,.95); o.append((s>.85*t).mean()) if t>1e-3 else 0
    return np.median(o),min(o),max(o),len(o)
rng=np.random.default_rng(1); N1=rng.normal(size=8820*60)
A=[(k,recording(k)) for k in ("long","early","late")]+[("plain noise",N1),("plain noise clipped by us at a tenth of its level",np.clip(N1,-.1,.1)),("a sine",np.sin(np.arange(8820*60)*.1))]
for n,f in (("DELOCK","one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"),("REDLOC","one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"),("RETIO","one-offs/second-channel/RETIO-80pIrtSdFsU.webm"),("LOVE","one-offs/second-channel/LOVE-y7FTAXLzWzg.webm"),("DEPTH, first 10 min","one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4"),("BELT 15","stabilitory-newing-BELT/⊕BELT 15.mp4"),("NEO restored",os.environ["HE"]+"/../unstretched/neo.flac")): A.append((n,dec(f if f[0]=="/" else P+f,0,600)))
for n,x in A: print("%-50s middle %.0f%%, from %.0f%% to %.0f%% (%d pieces)"%(n,*[100*v for v in share(x)[:3]],share(x)[3]))
