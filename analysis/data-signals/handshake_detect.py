"""python handshake_detect.py ZUFCHOVIDEO RELOCKVIDEO : the detectors on the handshake second alone (all nine passes, forwards, backwards, and three times in a row), each channel; then the lines in the spectrum of RELOCK, whose steady phase turns look like PSK31"""
import sys,os,subprocess,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import levels
def read(f,ss,t,ch):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",f,"-t",str(t),"-af",f"pan=mono|c0={ch}","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32)
rng=np.random.default_rng(1)
for ch in("FL","FR"):
    h=read(sys.argv[1],2.81,.98,ch);print("ZUFCHO",ch,"loudness %.4f"%h.std())
    if h.std()<1e-3:continue
    for nm,x in(("forwards",h),("backwards",h[::-1]),("three in a row",np.tile(h,3))):
        x=np.concatenate([np.zeros(44100*3,np.float32),x,np.zeros(44100*3,np.float32)]).astype(np.float32)+1e-5*rng.standard_normal(6*44100+len(x)).astype(np.float32);n=0
        for sp,t,r in levels.each(x):
            for q in r:n+=1;print(" ",nm,"speed",sp,q[0],q[1],q[2],str(q[3])[:140])
        print(" ",nm,"findings:",n)
x=read(sys.argv[2],600,60,"FR");n=1<<18;w=np.hanning(n);P=sum(np.abs(np.fft.rfft(x[i:i+n]*w))**2 for i in range(0,len(x)-n,n//2));f=np.fft.rfftfreq(n,1/44100);P=10*np.log10(P/P.max()+1e-12);k=[i for i in range(3,int(1500*n/44100)) if P[i]==P[max(0,i-60):i+61].max() and P[i]>-45]
print("RELOCK lines (Hz, dB):"," ".join(f"{f[i]:.2f}({P[i]:.0f})" for i in k))
