"""Written separately, no averages, no shared code: one raw play from HARVEST (from 5:35:21) against REDLOC slowed by us. python3 -B second_check.py HARVEST.webm REDLOC.webm DELOCK.mp4 > second_check.txt
20 s pieces, whitened 60 to 900 Hz, each allowed to land ANYWHERE in the slowed video. A true copy: all pieces at the same shift."""
import sys,subprocess,numpy as np; sr=4000
def rd(f,a=None,d=None,q=1.):
    c=["nice","ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(d)] if d else [])+["-i",f,"-map","0:a:0","-ac","1","-af","aresample=44100,asetrate=%d,aresample=%d"%(round(44100/q*1),sr),"-f","f32le","-"]; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).astype(float)
def white(x):
    n=2**int(np.ceil(np.log2(len(x)))); X=np.fft.rfft(x,n); f=np.fft.rfftfreq(n,1/sr); k=int(8*n/sr); c=np.cumsum(np.r_[0,abs(X)**2]); i=np.arange(len(X)); m=np.sqrt((c[np.minimum(i+k,len(X))]-c[np.maximum(i-k,0)])/(2*k))+1e-9; X=X/m; X[(f<60)|(f>900)|(abs(f-625)<8)]=0; return np.fft.irfft(X,n)[:len(x)]
H=white(rd(sys.argv[1],20121.36,546)); L=20*sr
for nm,f,qs in (("REDLOC",sys.argv[2],(2.0503,2.04,2.06,2.0)),("DELOCK",sys.argv[3],(3.12,3.1236))):
    for q in qs:
        Y=white(rd(f,q=q)); n=2**int(np.ceil(np.log2(len(Y)+L))); FY=np.fft.rfft(Y,n); c=np.cumsum(np.r_[0,Y**2]); e=np.sqrt(np.maximum(c[L:]-c[:-L],1e-9*c[-1])); o=[];b=[]
        for a in range(0,len(H)-L,L):
            p=H[a:a+L]/np.linalg.norm(H[a:a+L]); s=np.fft.irfft(FY*np.fft.rfft(p,n).conj(),n)[:len(e)]/e; r=np.fft.irfft(FY*np.fft.rfft(p[::-1],n).conj(),n)[:len(e)]/e; k=int(abs(s).argmax()); o.append((s[k],(k-a)/sr)); b.append(abs(r).max())
        sh=np.array([v[1] for v in o]); m=max(sh,key=lambda v:(abs(sh-v)<.06).sum()); g=abs(sh-m)<.06; print("%s slowed %.4f times: %d of %d pieces at one shift (%.2f s, within 0.06 s); their scores middle %.3f; highest backwards %.3f"%(nm,q,g.sum(),len(o),m,np.median([v[0] for v,u in zip(o,g) if u]),max(b)))
