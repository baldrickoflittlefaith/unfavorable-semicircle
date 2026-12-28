"""CRIMP's left channel: mnat calls it a pulse wave with rates 45.2, 1.90 and 16.67 Hz and a 30-a-second step. What repeats in it?
Use: python3 crimp_left.py FILE"""
import subprocess,sys,numpy as np
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",sys.argv[1],"-vn","-ar","11025","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,0].astype(float); R=11025
for a,b in ((24,32.5),(76,83.5),(1,14)):
    y=x[int(a*R):int(b*R)]; print("%g to %g s: near the top %.3f, near the bottom %.3f"%(a,b,(y>.8).mean(),(y<-.8).mean()))
    z=(y>0).astype(float); z-=z.mean(); n=len(z); G=np.abs(np.fft.rfft(z*np.hanning(n),1<<19))/n*4; f=np.fft.rfftfreq(1<<19,1/R); 
    k=[i for i in range(1,len(G)-1) if G[i]>G[i-1] and G[i]>=G[i+1] and f[i]<400]; k=sorted(k,key=lambda i:-G[i])[:16]; print("  strongest tones (Hz, height):"," ".join("%.2f:%.3f"%(f[i],G[i]) for i in k))
    ac=np.fft.irfft(np.abs(np.fft.rfft(z,2*n))**2)[:n]/np.arange(n,0,-1); ac/=ac[0]; L=np.arange(60,min(n//2,5*R)); p=[l for l in L[1:-1] if ac[l]>ac[l-1] and ac[l]>=ac[l+1]]; p=sorted(p,key=lambda l:-ac[l])[:8]; print("  repeats after (ms, likeness):"," ".join("%.1f:%.3f"%(l/R*1000,ac[l]) for l in p))
