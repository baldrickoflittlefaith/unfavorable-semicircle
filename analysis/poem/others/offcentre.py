"""Does an off-centre soundtrack look like plain text played as 8-bit sound?   python3 -I offcentre.py VIDEO...
For five minutes from each file: the level it rests at, as a byte (a space is 32, digits 48-57, letters 97-122),
and the highest pitch that carries sound. Text at R characters a second has almost nothing above R/2."""
import sys,subprocess,os,numpy as np
for f in sys.argv[1:]:
    n=os.path.basename(f)[:22]; D=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout or 0)
    for at in (.02,.35,.7):
        b=subprocess.run(["ffmpeg","-v","error","-ss",str(D*at),"-i",f,"-map","a:0","-t","100","-ar","44100","-f","f32le","-ac","2","-af","pan=stereo|c0=c0|c1=c1","-"],capture_output=True).stdout
        x=np.frombuffer(b,"<f4").reshape(-1,2)
        if len(x)<65536: continue
        for ch in ((0,1) if np.abs(x[:,0]-x[:,1]).max()>.01 else (0,)):
            y=x[:,ch].astype(float); by=y*128+128; w=np.hanning(65536); P=np.mean([np.abs(np.fft.rfft((y[i:i+65536]-y[i:i+65536].mean())*w))**2 for i in range(0,len(y)-65535,65536)],0)
            fr=np.fft.rfftfreq(65536,1/44100); cum=np.cumsum(P)/P.sum(); e=[float(fr[np.searchsorted(cum,q)]) for q in (.5,.99,.999)]
            print(f"{n:22s} at {D*at:7.0f}s ch{ch} rests at byte {np.median(by):6.1f} (5%-95%: {np.percentile(by,5):.0f} to {np.percentile(by,95):.0f}) half/99%/99.9% of sound below {e[0]:.0f}/{e[1]:.0f}/{e[2]:.0f} Hz")
