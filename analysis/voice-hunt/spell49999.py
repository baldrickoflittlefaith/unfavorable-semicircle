"""spell49999.py FILE TEMPLATE.npy SEGMENTS.json: every character's best score in 0.6 s steps around the three spoken places of BRILL 49999 (4 kHz, 90-1700 Hz, raw and whitened, left/right/left minus right)"""
import sys,json,subprocess,numpy as np
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; SR=4000; t=np.load(sys.argv[2]).astype(float)
def bp(F,n): f=np.fft.rfftfreq(n,1/SR); F[...,(f<90)|(f>1700)]=0; return F
def rs(x): m=len(x)//4*4; F=np.fft.rfft(x[:m]); return np.fft.irfft(F[:m//8+1],m//4)/4
T=[rs(t[int((s["start"]-.03)*16000):int((s["start"]+max(s["length"],.3)+.05)*16000)]) for s in json.load(open(sys.argv[3]))]
for st in (100,629,995.5):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(st),"-i",sys.argv[1],"-t","14","-ar","4000","-f","s16le","-"],capture_output=True).stdout,np.int16).reshape(-1,2).astype(float); N=1<<17; best={}
    for c,a in (("L",q[:,0]),("R",q[:,1]),("D",q[:,0]-q[:,1])):
        A=bp(np.fft.rfft(a-a.mean(),N),N)
        for w in (0,1):
            W=1/np.sqrt(np.convolve(abs(A)**2,np.ones(513)/513,"same")+1e-6*(abs(A)**2).max()) if w else 1; B=A*W; y=np.fft.irfft(B,N); cs=np.concatenate([[0],np.cumsum(y*y)])
            for k,x in enumerate(T):
                F=bp(np.fft.rfft(x,N),N)*W; r=np.abs(np.fft.irfft(B*np.conj(F),N))[:len(a)]; e=np.minimum(np.arange(len(a))+len(x),N); r/=np.sqrt((cs[e]-cs[:len(a)]+cs[-1]/len(a)*50)*(abs(F)**2).sum()*2/N)
                for j in range(0,len(a),2400): i=j+int(r[j:j+2400].argmax()); best.setdefault((w,j),[]).append((r[i],AL[k],c,round(st+i/SR,2)))
    print("from",st)
    for (w,j),v in sorted(best.items(),key=lambda z:(z[0][1],z[0][0])):
        v.sort(reverse=True); u=next(x for x in v if x[1]!=v[0][1])
        if v[0][0]>(.33 if w else .6) and v[0][0]>1.15*u[0]: print(f"   {v[0][3]:8.2f}s {v[0][1]} {v[0][0]:.2f} ({'whitened' if w else 'raw'}, {v[0][2]}) next {u[1]} {u[0]:.2f}")
