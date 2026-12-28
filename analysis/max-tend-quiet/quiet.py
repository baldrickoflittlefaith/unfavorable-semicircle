"""Is there quiet sound left in MAX TEND after the voice?   python3 -I analysis/max-tend-quiet/quiet.py VIDEO
The signal sits off centre, so first follow that offset, then remove it and measure what remains."""
import numpy as np, subprocess, sys
R=8000; b=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-map","a:0","-ar",str(R),"-f","f32le","-ac","1","-"],capture_output=True).stdout
x=np.frombuffer(b,"<f4").astype(float); w=R//10; n=len(x)//w; X=x[:n*w].reshape(n,w); mid=np.median(X,1)
j=np.flatnonzero(np.abs(np.diff(mid))>.01); print("length %.1f s"%(len(x)/R)); print("jumps in the offset (s: from -> to):",", ".join(f"{(i+1)/10:.1f}: {mid[i]:.3f} -> {mid[i+1]:.3f}" for i in j[:40]),"| total",len(j))
r=X-mid[:,None]; db=20*np.log10(np.sqrt((r**2).mean(1))+1e-9); pk=np.abs(r).max(1)
for a,b_ in ((0,20),(20,60),(60,300),(300,900),(900,n/10)):
    s=slice(int(a*10),int(b_*10)); print(f"{a:.0f}-{b_:.0f} s: typical level without the offset {np.median(db[s]):.0f} dB, loudest tenth {db[s].max():.0f} dB, clicks above 0.003: {(pk[s]>.003).sum()}")
c=np.flatnonzero(pk>.003); c=c[c>600]; print("clicks after 1:00 (s):",[round(i/10,1) for i in c[:40]],"total",len(c))
