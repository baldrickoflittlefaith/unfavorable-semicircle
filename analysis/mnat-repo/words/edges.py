"""What stands at the very beginning, between the list and the main text, and after the main text, in CLEAN's right channel.
Use: python3 edges.py CLEAN_0_rar.mp4 T0   (T0: sample at which the list 0 to Z starts, from greet.py)"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
p,t0=sys.argv[1],float(sys.argv[2])
def load(ss,t): return 128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-ss",str(ss),"-t",str(t),"-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
x=load(0,3); at=lambda t:np.interp(t,np.arange(len(x)),x)
n=np.arange(-int(t0/88.2),160); v=at(t0+88.2*n)
sh=lambda z:"".join(chr(int(round(c))) if 32<=round(c)<127 else "\\r" if round(c)==13 else "\\n" if round(c)==10 else "." for c in z)
print("500 a second, grid of the list. Values with their place (0 = the first character of the list)")
for i in range(0,len(n),15): print("%5d"%n[i],v[i:i+15].round(1),sh(v[i:i+15]))
i=np.flatnonzero(np.abs(x-128)>3); print("first sample more than 3 from silence:",i[0],"= place %.2f"%((i[0]-t0)/88.2))
y=load(996.5,3); a=np.arange(len(y))/44100+996.5
for t in np.arange(0,2.0,.1): q=y[int(t*44100):int((t+.1)*44100)]; print("  %.1f s mean %.1f range %.0f"%(996.5+t,q.mean(),np.ptp(q)))
# the end tone: period by self-likeness, then its overtones
for a0 in (997.60,997.65,997.70):
    z=y[int((a0-996.5)*44100):int((a0+.25-996.5)*44100)]; z=z-z.mean(); L=np.arange(60,2000)
    c=[np.corrcoef(z[:-l],z[l:])[0,1] for l in L]; pk=[(round(c[i],4),int(L[i])) for i in range(1,len(c)-1) if c[i]>c[i-1] and c[i]>c[i+1] and c[i]>.5]; print("end tone from",a0,"self-likeness peaks (likeness, samples):",pk[:8])
