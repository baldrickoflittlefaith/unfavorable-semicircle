#!/usr/bin/env python3
"""Is the picture stable? python3 -I hs_check.py CURVES.npz 'ZUFCHO|1|2.78|1.02' OUT.png 'copy|channel|start|length' ...
1 two fits, each blind to a random half of the 3 ms blocks, compared pixel by pixel. 2 every other copy fitted on its own (its clip level taken as 80 % line, slow drift allowed), compared after aligning. 3 spectrograms of the clipped sound, the rebuilt clipped sound and the rebuilt sound without clipping."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,wave,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals/part2"); from envelopes import *; from spec import load
from PIL import Image,ImageDraw
z=np.load(sys.argv[1]); F,P,A=z["F"],z["P"],z["A"]; t,x=get(sys.argv[2],16); b=(t/.003).astype(int); H=(np.random.default_rng(7).random(b.max()+1)<.5)[b]; M=[]
for h in(H,~H): M.append(solve(t,x,F,P,.01,.2,hold=h)[0])
def cmp(a,b): return "all %.2f"%np.corrcoef(a.ravel(),b.ravel())[0,1]+"  per row, high to low "+" ".join("%.2f"%np.corrcoef(u,v)[0,1] for u,v in list(zip(a,b))[::-1])
print("half against half:",cmp(*M)); print("half against full:",cmp(M[0],A[:,:M[0].shape[1]]))
full=load(sys.argv[2].split("|")[0],2.78,1.02)[:,1].astype(float)
for j in sys.argv[4:]:
    f,c,s,d=j.split("|"); y=load(f,float(s)-.05,float(d)+.1)[:,int(c)].astype(float); N=1<<18; r=np.fft.irfft(np.fft.rfft(y,N)*np.conj(np.fft.rfft(full,N))); k=int(np.abs(r[:6000]).argmax()); y=np.sign(r[k])*y[k:k+len(full)]; n=min(len(y),len(full)); print(f.rsplit("/",1)[-1][:18],"start %.4f"%(float(s)-.05+k/44100),"wave corr %.3f"%np.corrcoef(y[:n],full[:n])[0,1],end=" ")
    B=solve(t[:n//16],y[:n:16][:n//16],F,P,.01,.2,cut=.75)[0]; m=min(B.shape[1],A.shape[1]); print("picture:",cmp(B[:,:m],A[:,:m]),flush=True)
T=np.arange(44900)/44100; p=np.array([np.interp(T,z["T"],a) for a in A]); w=sum(a*np.cos(2*np.pi*f*T+q) for a,f,q in zip(p,F,P)); im=Image.new("RGB",(1100,3*260),"white"); d=ImageDraw.Draw(im); n=4096
for i,(v,l) in enumerate(((full,"ZUFCHO"),(np.clip(w,-1,1),"rebuilt from ten tones, clipped"),(w/np.abs(w).max(),"rebuilt, not clipped"))):
    q=np.pad(v,n//2); G=np.array([np.abs(np.fft.rfft(q[a:a+n]*np.hanning(n),4*n))[:int(1200*4*n/44100)] for a in range(0,len(v)-1,45)]).T; g=20*np.log10(G+1e-6); hi=np.percentile(g,99.8); im.paste(Image.fromarray((255*(1-np.clip((g[::-1]-hi+45)/45,0,1))).astype(np.uint8)).resize((1040,235)),(50,i*260+16)); d.text((52,i*260+2),l+"   0 to 1200 Hz",fill="red")
    d.text((4,i*260+16+int(235*(1-492/1200))-5),"492",fill="blue")
im.save(sys.argv[3])

for nm,v in(("clipped",np.clip(w,-1,1)*.8),("unclipped",w/np.abs(w).max()*.9)):
    g=wave.open(sys.argv[3][:-4]+"_"+nm+".wav","wb"); g.setnchannels(1); g.setsampwidth(2); g.setframerate(44100); g.writeframes((v*32000).astype("<i2").tobytes()); g.close()
