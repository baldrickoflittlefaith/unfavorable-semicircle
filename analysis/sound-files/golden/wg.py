"""For each byte rate: cut the sound off at half the rate, sample it, and let ../wiggle.c find the nearest text bytes (digits . - , space CR LF).
Prints the lowest left over sd over 8 phases. CULLET (real text, 300 characters a second, its own reading leaves 0.168) is the control.
  cd analysis/sound-files/golden; gcc -O2 -shared -fPIC ../wiggle.c -o wiggle.so -lm
  OPENBLAS_NUM_THREADS=1 nice python3 -I wg.py ../../../one-offs/ot-channel/*CULLET*.mp4 ../../../one-offs/second-channel/*GOLDEN*.webm > wg.txt   (about 15 minutes)"""
import numpy as np,subprocess,sys,ctypes
L=ctypes.CDLL("./wiggle.so"); al=np.zeros(256,"u1"); al[[10,13,32,44,45,46]+list(range(48,58))]=1
def wig(v):
    v=np.ascontiguousarray(v,"f4"); out=np.zeros(len(v),"u1"); amp=np.zeros(len(v),"f4"); p=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    L.wiggle(p(v),ctypes.c_long(len(v)),p(al),ctypes.c_float(.3),p(out),p(amp))
    return float(np.std(v-amp*(1-2.*(np.arange(len(v))&1))-out)),out
def dec(f,t,d): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-threads","1","-ss",str(t),"-i",f,"-map","0:a:0","-t",str(d),"-af","pan=mono|c0=c0","-ar","44100","-f","f32le","-"],capture_output=True).stdout,"<f4").astype(float)*128+128
def scan(x,Rs,dur,nph=8):
    N=len(x); F=np.fft.rfft(x); f=np.fft.rfftfreq(N,1/44100); ix=np.arange(N); res=[]; y=None; cut=-1
    for R in Rs:
        c=np.ceil(R/2/5)*5 if False else R/2
        if abs(c-cut)>.5: cut=c; y=np.fft.irfft(F*np.clip((c*1.03-f)/(c*.03),0,1),N)
        k=np.arange(int(dur*R))
        r=min((wig(np.interp((k+q/nph)*44100/R+4410,ix,y))[0],q) for q in range(nph)); res.append((r[0],float(R),r[1]))
    med=float(np.median([a for a,*_ in res])); res.sort(); return [(round(a,3),round(b,2),q) for a,b,q in res[:5]],round(med,3),res,y
def window(f,t,dur): return dec(f,t-.1,dur+.3)
c=window(sys.argv[1],1151,2); print("CULLET 250..350",scan(c,np.arange(250,350,.05),2)[:2],flush=True)
for t in (12534.9,12082.5,6056.5,19990.7):
    x=window(sys.argv[2],t,2.6); print("GOLDEN",t,scan(x,np.arange(100,900,.05),2.6)[:2],flush=True)
