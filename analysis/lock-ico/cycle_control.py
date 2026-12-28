"""Controls for cycle.py (CHECKS.txt, E): cycles that sound compression would favour, the right channel, and Doom 3's bytes alone, compressed.
  python3 -I -B analysis/lock-ico/cycle_control.py LOCK.f32 DOOM3.exe        needs ffmpeg"""
import sys, os, subprocess, tempfile, numpy as np
x=np.memmap(sys.argv[1],"<f4","r").reshape(-1,2); tmp=tempfile.mkdtemp()
def z(v,P): d=np.abs(np.diff(np.asarray(v,float))); d-=d.mean(); i=np.arange(len(d)); return abs((d*np.exp(-2j*np.pi*i/P)).sum())/np.sqrt(len(d)/2)/d.std()
E=[372,400,480,560,600,700,800,900,1000,1100,1200,1300,1400,1500,1640]
# doom only
P=32.6978;E0=126750; t=np.arange(560*48000,960*48000); j=((t-E0)/P).astype(int); rb=np.fromfile(sys.argv[2],"u1").astype(float)[::-1]; v=(rb[j]-128)/128
v=np.convolve(v,np.ones(5)/5,"same"); v=v/v.std()*x[560*48000:960*48000,0].std(); v=v.clip(-1,1).astype("<f4")
out={}
for c,ext in (("aac","m4a"),("libopus","ogg")):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-c:a",c,"-b:a","96k",os.path.join(tmp,f"c.{ext}")],input=v.tobytes(),check=True)
    out[c]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",os.path.join(tmp,f"c.{ext}"),"-ar","48000","-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,"<f4")
print("stretch | left: 32, 1024/31, 1024/33, 1024/16 | right: 32")
for a,e in zip(E,E[1:]):
    l,r=x[a*48000:e*48000,0],x[a*48000:e*48000,1]; print(a,e,[round(z(l,p),1) for p in (32,1024/31,1024/33,64)],round(z(r,32),1),flush=True)
for c,w in out.items(): print("Doom alone",c,[(k,round(z(w[k*4800000:(k+1)*4800000],32),1),round(z(w[k*4800000:(k+1)*4800000],P),1)) for k in range(4)])
