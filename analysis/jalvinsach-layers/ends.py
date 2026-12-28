"""C and D (the half seconds at the start and end) against the handshake and the voice.  python -B ends.py WORK > ends.txt"""
import os,sys,subprocess,numpy as np; from scipy.signal import resample; from scipy.fft import rfft,irfft,next_fast_len
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; r=np.load(W+"r.npy").astype(float); S=8000
def snd(f,ch): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",P+f,"-af","pan=mono|c0=c%d"%ch,"-ar",str(S),"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float)
def bp(x,lo=60,hi=3500):
    n=next_fast_len(len(x)); F=rfft(x,n); f=np.fft.rfftfreq(n,1/S); F[(f<lo)|(f>hi)]=0; return irfft(F,n)[:len(x)]
z=snd("one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm",1); hs=z[int(2.81*S):int(3.79*S)]; v=snd("analysis/voice-page/full-reading.mp3",0)
REF={"handshake":np.pad(hs,int(.6*S)),"voice, full reading":np.pad(v,int(.6*S)),"handshake, clipped":np.sign(np.pad(hs,int(.6*S))),"voice, clipped":np.tanh(np.pad(v,int(.6*S))/v.std()*20)}; REF={k:bp(x) for k,x in REF.items()}
def score(p,x):
    m=next_fast_len(len(x)+len(p)); c=irfft(rfft(x,m)*np.conj(rfft(p,m)),m)[:len(x)-len(p)]; e=np.r_[0,np.cumsum(x*x)]; e=e[len(p):-1]-e[:-len(p)-1]; s=c/np.sqrt(np.maximum(e,.05*e.max())*(p@p)); k=int(np.abs(s).argmax()); return s[k],k/S-.6
Q=[44100,48000,22050,11025,8000]+[44100*1.005**i for i in range(-139,140)]
for nm,a,b in (("C, start",930,23789),("D, end",7748959,7772512),("first 0.98 s",23,43241),("last 0.98 s",7733733,7776951)):
    for k,x in REF.items():
        o=[];bk=[]
        for q in Q:
            n=int(round((b-a)*S/q)); 
            if n>=len(x)-10: continue
            p=bp(resample(r[a:b]-r[a:b].mean(),n)); p=p-p.mean(); s,t=score(p,x); o.append((abs(s),q,t,s)); bk.append(abs(score(p[::-1],x)[0]))
        o1=sorted(o,reverse=True); print("%-13s %-20s best %.3f at %.0f values a second, place %.4f s, sign %+d; next %s; at 44,100: %.3f at %.4f s; backwards highest %.3f"%(nm,k,o1[0][0],o1[0][1],o1[0][2],np.sign(o1[0][3]),"%.3f (%.0f)"%o1[1][:2],o[0][0],o[0][2],max(bk)),flush=True)
