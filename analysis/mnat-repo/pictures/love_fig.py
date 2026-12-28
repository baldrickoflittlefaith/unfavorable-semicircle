"LOVE: the four heights and the two sounds. Run from the project folder."
import numpy as np, subprocess, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
w=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","one-offs/second-channel/LOVE-y7FTAXLzWzg.webm","-f","f32le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.float32)
d=np.abs(np.diff(w));f=np.r_[False,(d[1:]<.03)&(d[:-1]<.03),False]
L=np.array([-.59,-.41,-.11,.07]);x=np.abs(w[:,None]-L);k=x.argmin(1);ok=(x.min(1)<.05)&f;i=np.where(ok,np.arange(len(w)),0);np.maximum.accumulate(i,out=i);k=k[i]
A=(k>=2)*1.;B=(k%2)*1.
n=int(.03*44100);s=max((s for s in range(44100,44100*90,n//2) if ok[s:s+n].mean()>.5),key=lambda s:min(np.bincount(k[s:s+n][ok[s:s+n]],minlength=4)))
plt.rcParams.update({"font.size":17});F,(a,b)=plt.subplots(2,1,figsize=(10,9),gridspec_kw=dict(height_ratios=[1,1.7]))
a.hist(w[f],np.arange(-1,.5,.01),color="#4477aa");a.set_yticks([]);a.set_xlabel("height of the wave, where it is level");a.set_title("Four heights",loc="left")
t=np.arange(n)/44.1
b.plot(t,w[s:s+n],color="#4477aa",lw=1.8);b.plot(t,A[s:s+n]*.48-1.75,color="#cc6677",lw=1.8);b.plot(t,B[s:s+n]*.19-2.25,color="#228833",lw=1.8);b.set_yticks([-.26,-1.5,-2.15],["LOVE","louder\nsound","quieter\nsound"]);b.set_xlabel("thousandths of a second, from %.2f s"%(s/44100))
F.tight_layout();F.savefig("analysis/mnat-repo/pictures/love-layers.png",dpi=100)
