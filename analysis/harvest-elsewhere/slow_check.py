"""Written separately, no averages: single raw plays of the two tone recordings against HARVEST itself sped up 44,100 / 625 = 70.56 times. python3 -B slow_check.py HARVEST.webm OUT.mp3 > slow_check.txt
HARVEST at 125 points a second, read as 8,820 a second, is exactly that. 15 s pieces, any place allowed."""
import sys,subprocess,numpy as np; S=8820
def rd(ar,a=None,d=None): return np.frombuffer(subprocess.run(["nice","ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(d)] if d else [])+["-i",sys.argv[1],"-map","0:a:0","-ac","1","-ar",str(ar),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
h=rd(1000); X=np.fft.rfft(h); n=len(h)//8; h=np.fft.irfft(X[:n//2+1],n); del X
def white(x,lo,hi): N=2**int(np.ceil(np.log2(len(x)))); X=np.fft.rfft(x,N); f=np.fft.rfftfreq(N,1/S); k=int(8*N/S); c=np.cumsum(np.r_[0,abs(X)**2]); i=np.arange(len(X)); X/=np.sqrt((c[np.minimum(i+k,len(X))]-c[np.maximum(i-k,0)])/(2*k))+1e-9; X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,N)[:len(x)]
def test(q,nm,a,d):
    y=h if q==70.56 else np.interp(np.arange(int(len(h)*70.56/q))*q/70.56,np.arange(len(h)),h); y=white(y,60,900); p=white(rd(S,a,d),60,900); L=15*S; N=2**int(np.ceil(np.log2(len(y)+L))); F=np.fft.rfft(y,N); c=np.cumsum(np.r_[0,y**2]); e=np.sqrt(np.maximum(c[L:]-c[:-L],1e-7*c[-1])); o=[];b=[]
    for i in range(0,len(p)-L,L): u=p[i:i+L]/np.linalg.norm(p[i:i+L]); s=np.fft.irfft(F*np.fft.rfft(u,N).conj(),N)[:len(e)]/e; r=np.fft.irfft(F*np.fft.rfft(u[::-1],N).conj(),N)[:len(e)]/e; k=abs(s).argmax(); o.append((s[k],(k-i)/S)); b.append(abs(r).max())
    sh=[v[1] for v in o]; m=max(sh,key=lambda v:sum(abs(v-w)<.01 for w in sh)); g=[v for v in o if abs(v[1]-m)<.01]; print("%s, HARVEST sped up %.2f times: %d of %d pieces within 0.01 s of one shift, middle score %+.2f, best backwards %.2f; the play's start is HARVEST second %.0f slowed"%(nm,q,len(g),len(o),np.median([v[0] for v in g]),max(b),m*q))
for q in (70.56,70.2,72.): test(q,"first tone recording, play at 2:52:49",10368.9,174); test(q,"second, play at 5:54:22, from its 71st second",21261.87+71,101)
z=white(h,40,4300)
z=h-np.convolve(h,np.ones(441)/441,"same"); g=np.sqrt(np.convolve(z**2,np.ones(S)/S,"same")); z=z/(g+.05*g.max()); z=(z/np.abs(z).max()*30000).astype("<i2"); subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(S),"-ac","1","-i","-","-ar","11025","-b:a","32k",sys.argv[2]],input=z.tobytes())
print("HARVEST sped up lasts %.1f s"%(len(h)/S))
