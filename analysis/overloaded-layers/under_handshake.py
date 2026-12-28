"""Test (iii): is the piece under the handshake a sum of the handshake and a second two-level sound?  python -B under_handshake.py WORK > under_handshake.txt"""
import os,sys,subprocess,numpy as np; from scipy.signal import fftconvolve; from hlib import *
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"
def hand(rate):   # sides of ZUFCHO's handshake, 2.71 to 3.89 s, as if it had been stored at 48,000 and played at `rate`
    z=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",P+"one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm","-af","pan=mono|c0=c1,aresample=%d"%rate,"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float); return z[int(2.71*rate):int(3.89*rate)]
def best(p,h):    # p: known states (-1,0,1); place of h[0] in p
    n=len(p); hp=np.sign(h)*(np.abs(h)>.2); c=fftconvolve(p,hp[::-1]); e=fftconvolve((p!=0).astype(float),np.abs(hp)[::-1]); q=c/np.sqrt(np.maximum(e,.2*e.max())*max(1,(p!=0).sum())); i=int(q.argmax()); return i-len(h)+1,q[i]
def lay(h,o,n): y=np.zeros(n); a,b=max(0,o),min(n,o+len(h)); y[a:b]=h[a-o:b-o] if b>a else 0; return y
def contra(s,y,g=3):
    j=np.nonzero(np.sign(y[1:])!=np.sign(y[:-1]))[0]; m=np.zeros(len(y),bool); m[j]=True; near=np.convolve(m,np.ones(2*g+1),"same")>0; j=np.nonzero(s[1:]!=s[:-1])[0]; m[:]=False; m[j]=True; near|=np.convolve(m,np.ones(2*g+1),"same")>0; k=(s!=0)&(np.abs(y)>.3)&~near; return k.sum(),np.mean(np.sign(y[k])!=s[k]) if k.any() else 1
if __name__=="__main__":
    for nm,f,a,b in (("FOLD start","fold",.03,.44),("FOLD end","fold",None,None),("RAPID start","rapid",.03,.43),("RAPID end","rapid",51.10,51.70)):
        X=np.memmap(W+f+".s16","i2","r"); 
        if a is None: e=np.nonzero(np.abs(X)>300)[0][-1]/SR; a,b=e-.05,e
        x=X[int(a*SR):int(b*SR)].astype(float)/32768
        print("%s, %.3f to %.3f s"%(nm,a,b)); t=[]
        for i in range(int((b-a)/.05)):
            y=x[int(i*.05*SR):int((i+1)*.05*SR)]; k,m,s,w,n=H(y); t.append("%d[%s]"%(k," ".join("%.2f"%q for q in m)))
        print("   heights every 0.05 s:"," ".join(t)); k,m,s,w,n=H(x); print("   whole piece: k=%d heights %s shares %s within %.4f near %.2f"%(k,np.round(m,3),np.round(s,2),w,n))
        three={"fold":(-.95,-.57,-.19) if a<1 else (-.38,0,.38),"rapid":(-.94,0,.94)}[f]; st=np.abs(x[:,None]-np.array(three)[None]).argmin(1)-1.
        for rate in (44100,48000,22050,11025,8000):
            # rate = how the file's 48,000 values a second are played: the sound resampled to 44,100 after a change of speed of rate/44,100... speed 1 = 44,100
            h=hand(int(round(44100*44100/rate)) if rate!=44100 else 44100); o,q=best(st,h); y=lay(h,o,len(st)); n,c=contra(st,y); o2,q2=best(st,h[::-1]); n2,c2=contra(st,lay(h[::-1],o2,len(st)))
            print("   handshake at speed %.4f: likeness %.3f, its start at %.4f s; contradictions %.2f%% of %d; backwards %.3f, %.1f%% of %d"%(rate/44100,q,a+o/SR,100*c,n,q2,100*c2,n2))
            if rate==44100: Y=y; O=o; h1=h
        print("   laid wrong by ms:"," ".join("%d:%.0f%%"%(d,100*contra(st,lay(h1,O+int(d*44.1),len(st)))[1]) for d in(-50,-20,-10,-5,5,10,20,50)))
