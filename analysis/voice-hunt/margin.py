"""margin.py FILE TEMPLATE.npy SEGMENTS.json T...: at each time, the six best of the 36 known clips in 3 s from T-1 (mix, 4 kHz, 90-1700 Hz, forwards; whitened over the window, and raw)"""
import sys,json,subprocess,numpy as np
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; t=np.load(sys.argv[2]).astype(float)
def rs(x): m=len(x)//4*4; F=np.fft.rfft(x[:m]); return np.fft.irfft(F[:m//8+1],m//4)/4
T=[rs(t[int((s["start"]-.03)*16000):int((s["start"]+max(s["length"],.3)+.05)*16000)]) for s in json.load(open(sys.argv[3]))]; N=1<<15; f=np.fft.rfftfreq(N,1/4000); b=(f>90)&(f<1700)
for st in map(float,sys.argv[4:]):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(max(st-1,0)),"-i",sys.argv[1],"-t","4","-ac","1","-ar","4000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float); q=q-q.mean(); A=np.fft.rfft(q,N)*b
    for w in (0,1):
        W=1/np.sqrt(np.convolve(abs(A)**2,np.ones(129)/129,"same")+1e-9*(abs(A)**2).max()) if w else 1; B=A*W; y=np.fft.irfft(B,N); c=np.concatenate([[0],np.cumsum(y*y)]); L=[]
        for k,x in enumerate(T):
            F=np.fft.rfft(x,N)*b*W; r=np.abs(np.fft.irfft(B*np.conj(F),N))[:len(q)]; e=np.minimum(np.arange(len(q))+len(x),N); r/=np.sqrt((c[e]-c[:len(q)]+c[-1]*.02)*(abs(F)**2).sum()*2/N); i=int(r.argmax()); L.append((round(float(r[i]),2),AL[k],round(max(st-1,0)+i/4000,2)))
        print(st,"white" if w else "raw",sorted(L,reverse=True)[:5])
