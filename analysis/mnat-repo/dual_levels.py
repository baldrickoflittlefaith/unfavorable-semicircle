"""Reads the held levels in DUAL's sound as text and draws one round. python3 dual_levels.py DUAL_5.mp4 OUT.png"""
import subprocess,sys,numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
y=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",sys.argv[1],"-vn","-ar","1000","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,0].astype(float)
z=np.convolve(y,np.ones(50)/50,"same")[::5]; sd=np.array([z[i:i+40].std() for i in range(0,len(z)-40,20)]); fl=sd<.0012; L=[];i=0
while i<len(fl):
    j=i
    while j<len(fl) and fl[j] and abs(z[j*20:j*20+40].mean()-z[i*20:i*20+40].mean())<.0018: j+=1
    if j-i>=6 and abs(z[i*20+20:j*20+10].mean())>.09: L.append((i*.1,(j-i)*.1,z[i*20+20:j*20+10].mean()))
    i=max(j,i+1)
L=np.array(L); u=.0026521  # unit found by a search from .0022 to .0031, own_check.py
n=len(L)//17*17; T=L[:n].reshape(-1,17,3); m=np.median(T[:,:,2],0)
print("rounds",len(T),"first letter at",T[:3,0,0].round(1),"s; from round to round",np.diff(T[:,0,0]).round(1)[:12])
print("start of each letter after the first, s:",np.median(T[:,:,0]-T[:,:1,0],0).round(1)); print("length of the quiet part: %.1f s"%np.median(T[:,-1,0]+T[:,-1,1]-T[:,0,0]))
for a in m: print("%8.4f  %7.2f  %s"%(a,128+a/u,chr(int(round(128+a/u)))))
# also with silence unknown: which other shifts give only capital letters
c=np.round(m/u).astype(int)
print("silence at other numbers, only capitals:",[(s,"".join(chr(s+v) for v in c)) for s in range(256) if all(65<=s+v<=90 for v in c)])
t0=T[1,0,0]; a,b=int((t0-1.5)*200),int((t0+T[1,-1,0]-T[1,0,0]+3)*200); t=np.arange(a,b)/200
f,ax=plt.subplots(figsize=(11,4.6),dpi=110); ax.plot(t-t0,128+z[a:b]/u,color="#1f5f99",lw=1.4)
for (s,d,v),ch in zip(T[1],"THEREISALWAYSMORE"):
    ax.text(s-t0+d/2,128+v/u+1.6,"%s\n%.1f"%(chr(int(round(128+v/u))),128+v/u),ha="center",va="bottom",fontsize=11)
ax.set_ylim(60,100); ax.set_xlabel("Seconds from the first letter"); ax.set_ylabel("Height of the wave, as a character number"); ax.grid(alpha=.3)
for q in ("top","right"): ax.spines[q].set_visible(False)
f.tight_layout(); f.savefig(sys.argv[2])
