"""lead_check.py FILE... : the lead's own check of joins every 1,853 samples (at 44,100 a second), without the first program's code.
Said beforehand: the size of the fastest changes in the wave (third difference, each 5 ms put on one loudness) has steady rhythm at 44,100 / 1,853 = 23.79924 a second and
its multiples, in each quarter of the sound, more than at any other rate from 20 to 28; unrelated sounds do not. Phase is not used."""
import subprocess,sys,numpy as np
from scipy.ndimage import uniform_filter1d
SR=44100
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR),"-ac","1","-t","3000","-f","f32le","-"],capture_output=True).stdout,"f4").astype("f8")
    k=np.flatnonzero(abs(x)>1e-3); x=x[k[0]:k[-1]]; d=np.abs(np.diff(x,3)); d/=uniform_filter1d(d,221*8)+1e-7; d=np.minimum(d,12); B=12; d=d[:len(d)//B*B].reshape(-1,B).mean(1); d-=uniform_filter1d(d,400); fs=SR/B
    def score(y,F):                                      # sum over 25 multiples of strength against its surroundings
        N=1<<int(np.ceil(np.log2(len(y)*4))); S=np.abs(np.fft.rfft(y*np.hanning(len(y)),N))**2; h=N/fs; bg=uniform_filter1d(S,int(h*.6)|1)+1e-12; R=np.minimum(S/bg,30); s=0
        for m in range(1,26): s=s+R[np.round(F*m*h).astype(int)]
        return s/25
    T=len(d)/fs; F=np.arange(20,28,.06/T); s=score(d,F); i=int(s.argmax()); o=np.abs(F-F[i])>.05; g=lambda y,r:score(y,np.array([r-.1/T,r,r+.1/T])).max()
    q=[y for y in np.array_split(d,4)]; near=lambda y:(lambda FF:(lambda ss:FF[ss.argmax()])(score(y,FF)))(np.arange(20,28,.06*4/T))
    print("%-34s %5.0f s | best rate %.5f a second = %.2f samples, strength %.2f, next best elsewhere %.2f | at 1,853.0: %.2f | best in each quarter, samples: %s"%(f.split("/")[-1][:34],T,F[i],SR/F[i],s[i],s[o].max(),g(d,SR/1853),"  ".join("%.1f"%(SR/near(y)) for y in q)),flush=True)
