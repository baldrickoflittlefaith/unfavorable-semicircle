"""How the clip and DELOCK begin, the gain of every slice, and REDLOC's start.   python -B step3.py TMP"""
import sys, glob, os, subprocess, numpy as np
from scipy.signal import stft
H=os.path.dirname(os.path.abspath(__file__)); P=H+"/../.."; T=sys.argv[1]; SR=44100; Z=np.load(T+"/clips.npz"); D=np.load(T+"/D.npy").mean(1).astype(float); OFF=49835
db=lambda x:20*np.log10(np.sqrt((x*x).mean())+1e-9)
c=Z["cd022736"].mean(1).astype(float); w=SR//200
print("DELOCK, dB per 5 ms from 0.05 s:"," ".join("%.0f"%db(D[j*w:(j+1)*w]) for j in range(10,30)))
print("clip,   dB per 5 ms, same moments: "," ".join("%.0f"%db(c[OFF+j*w:OFF+(j+1)*w]) for j in range(10,30)))
w=SR//50; print("first 0.6 s of every slice, dB per 20 ms; and DELOCK there; then gain slice/DELOCK by half second")
def place(x):
    n=len(x); N=1<<(len(D)+n+2*SR).bit_length(); d=np.pad(D,SR*2); q=np.fft.irfft(np.fft.rfft(d,N)*np.conj(np.fft.rfft(x,N)),N)[:len(d)-n+1]; cs=np.r_[0,np.cumsum(d*d)]; return int(np.abs(q/np.sqrt(np.maximum(cs[n:]-cs[:-n],1e-7*n))).argmax())-2*SR
R=[]
for h in Z:
    x=Z[h].mean(1).astype(float); R.append((place(x),h,x))
for i,h,x in sorted(R,key=lambda r:r[0]):
    d=D[max(i,0):i+len(x)]; y=x[max(-i,0):][:len(d)]; print(h,"%.2f"%(i/SR),"slice"," ".join("%.0f"%db(x[j*w:(j+1)*w]) for j in range(12)),"| DELOCK"," ".join("%.0f"%db(D[i+j*w:i+(j+1)*w]) for j in range(12)) if i>=0 else "-","| gain"," ".join("%.2f"%(y[k:k+SR//2]@d[k:k+SR//2]/(d[k:k+SR//2]@d[k:k+SR//2])) for k in range(0,len(d)-SR//2+1,SR//2)))
f=glob.glob(P+"/one-offs/*/*REDLOC*")[0]; print("REDLOC file",os.path.basename(f))
Q=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); np.save(T+"/R.npy",Q)
print("REDLOC s",len(Q)/SR,"dB per 0.1 s from 0:"," ".join("%.0f"%db(Q[j*SR//10:(j+1)*SR//10]) for j in range(60)))
print("The line found earlier: REDLOC s = 64.17 + 1.524 x (DELOCK s - 40). Clip's start (DELOCK %.2f) = REDLOC %.2f; DELOCK 0.09 = REDLOC %.2f"%(-OFF/SR,64.17+1.524*(-OFF/SR-40),64.17+1.524*(.09-40)))
# notes: loudness per semitone over time, pitch lowered 8.5 semitones, clip slowed 1.524 times
def notes(x,rate,shift,fps=20.):
    hop=int(round(SR*rate/fps)); nw=int(4096*rate); W=np.hanning(nw); m=(len(x)-nw)//hop+1; S=np.array([np.abs(np.fft.rfft(x[k*hop:k*hop+nw]*W)) for k in range(m)]); F=np.fft.rfftfreq(nw,1/SR); g=300*2**(np.arange(0,30,.5)/12)*2**(shift/12.); Y=np.array([np.interp(g,F,s) for s in S]); return Y
def norm(Y,ref): Y=np.log(Y+1e-3*np.percentile(ref,95)); Y=Y-Y.mean(0); return Y-Y.mean(1,keepdims=True)
def slide(A,B):
    n=len(A); a=A-A.mean(0); out=[]
    for k in range(len(B)-n+1): b=B[k:k+n]; b=b-b.mean(0); out.append((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-12))
    return np.array(out)
YR=notes(Q,1.524,-8.5); YR=norm(YR,YR); fps=SR/round(SR*1.524/20)
def test(x,true,nm):
    Y=notes(x,1,0); A=norm(Y,Y); r=slide(A,YR); k=true*fps; lo,hi=max(0,int(k-4)),int(k+5); far=r.copy(); far[max(0,int(k-20)):int(k+21)]=-1; print("%-34s in REDLOC near the expected %.1f s: %.2f; best elsewhere %.2f at %.1f s; rank of place %d"%(nm,true,r[lo:hi].max(),far.max(),far.argmax()/fps,1+(far>r[lo:hi].max()).sum())); return r[lo:hi].max()>far.max()
exp=lambda t:64.17+1.524*(t-40)
ok=sum(test(x,exp(i/SR),h+" (whole, 4 s)") for i,h,x in sorted(R,key=lambda r:r[0])); print("best at the expected place:",ok,"of 27")
ok=sum(test(x[:OFF+4000],exp(i/SR),h+" (first 1.2 s)") for i,h,x in sorted(R,key=lambda r:r[0])); print("first 1.2 s, best at the expected place:",ok,"of 27")
