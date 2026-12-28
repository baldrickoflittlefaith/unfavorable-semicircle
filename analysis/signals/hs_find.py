#!/usr/bin/env python3
"""Where is ZUFCHO's handshake? python3 -I hs_find.py ZUFCHO.webm MAXSEC FILE...
Four 0.25 s pieces of it (2.80, 3.05, 3.30, 3.55 s, right channel) are correlated (normalised, 8 kHz, 60-3500 Hz, whitened a little by sign clipping) with every file, L, R, L-R, at speeds 1, .5, 2.
Prints the best place of each piece; a real copy has pieces 0.25 s apart."""
import sys,subprocess,numpy as np
R=8000
def rd(f,ss,t): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(ss),"-t",str(t),"-i",f,"-map","0:a:0","-ar",str(R),"-ac","2","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def bp(x):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);F[(f<60)|(f>3500)]=0;return np.fft.irfft(F,len(x))
z=bp(rd(sys.argv[1],0,4)[:,1]); T=[z[int(a*R):int((a+.25)*R)] for a in(2.80,3.05,3.30,3.55)]
B=300; M=float(sys.argv[2])
def ncc(x,t):
    N=1<<int(np.ceil(np.log2(len(x)+len(t)))); r=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(t,N)),N)[:len(x)-len(t)]
    p=np.concatenate([[0],np.cumsum(x*x)]); w=p[len(t):len(t)+len(r)]-p[:len(r)]; return np.abs(r)/np.sqrt(np.maximum(w,p[-1]/len(x)*len(t)*1e-3)*(t@t)+1e-9)
for f in sys.argv[3:]:
    best=[]; t0=0
    while t0<M:
        a=rd(f,t0,B+1)
        if len(a)<R//2: break
        for c,x in(("L",a[:,0]),("R",a[:,1]),("L-R",a[:,0]-a[:,1])):
            if x.std()<1e-5 or (c!="L" and np.abs(a[:,0]-a[:,1]).max()<1e-4): continue
            x=bp(x)
            for sp in(1,.5,2):
                q=[]
                for t in T:
                    n=int(round(len(t)/sp)); u=np.interp(np.arange(n)*sp,np.arange(len(t)),t); u=u-u.mean()
                    if n<len(x)-10: q.append(ncc(x,u))
                n=min(map(len,q)); s=int(.25/sp*R); L=n-3*s
                if L<10: 
                    k=[int(v.argmax()) for v in q]; best.append((max(v.max() for v in q),c,sp,round(t0+k[0]/R,3),[round(float(v.max()),2) for v in q])); continue
                m=np.stack([np.max(np.stack([q[i][max(0,i*s+d):][:L-8] for d in range(0,5,1)]),0)[:L-8] for i in range(4)]); g=np.sort(m,0)[-2:].mean(0)
                for _ in range(3):
                    k=int(g.argmax()); best.append((float(g[k]),c,sp,round(t0+k/R,3),m[:,k].round(2).tolist())); g[max(0,k-R//2):k+R//2]=0
        t0+=B
    best.sort(reverse=True); print(f.rsplit("/",1)[1][:28],"|"," | ".join("%.2f %s x%s @%.2f %s"%b for b in best[:3]),flush=True)
