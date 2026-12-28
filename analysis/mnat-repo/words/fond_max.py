"""Is MAX TEND's quiet sound the same wave as FOND 0's right channel, made quieter?
Rival (two separate encodings of one text): same characters, but fine structure between them does not agree and one factor does not serve.
Mark: likeness > 0.999 at one delay after 25 s, and left over under 5% of the wave; FOND's left channel as control.
Use: python3 fond_max.py MAXTEND FOND0"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30)); R=4000
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",f,"-vn","-ac","2","-ar",str(R),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2).astype(float)
m=load(sys.argv[1]); f=load(sys.argv[2]); print("lengths %.2f %.2f s"%(len(m)/R,len(f)/R))
def hp(x): return x-np.convolve(x,np.ones(R)/R,"same")
M=hp(m[:,0])
for ch in (1,0):
    F=hp(f[:,ch])
    a=slice(100*R,160*R); n=60*R; N=1<<20; pad=2*R; s=F[100*R-pad:160*R+pad]; c=np.fft.irfft(np.fft.rfft(s,N)*np.conj(np.fft.rfft(M[a],N)),N)[:2*pad+1]; d=int(np.argmax(c))-pad
    out=[]
    for t in (30,100,300,600,900,1200,1320,1480):
        u=M[t*R:(t+15)*R]; v=F[t*R+d:(t+15)*R+d]
        if v.std()<1e-6 or u.std()<1e-6: out.append((t,"silent")); continue
        g=(u@v)/(v@v); out.append((t,round(np.corrcoef(u,v)[0,1],5),round(g,4),round((u-g*v).std()/u.std(),4)))
    print("FOND 0","LR"[ch],"delay %.2f ms"%(d/R*1000),"(second, likeness, factor, left over):",out)
for t in (30,300,900,1310,1400,1640): print(t,"s mean heights: MAX %.4f FOND R %.4f"%(m[t*R:(t+3)*R,0].mean(),f[t*R:(t+3)*R,1].mean()))
