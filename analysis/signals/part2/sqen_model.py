#!/usr/bin/env python3
"""Can RESQEN be made from SQEN by one filter and clipping? python3 -I sqen_model.py SQEN.mp4 RESQEN.webm OUT
Learns a filter h (Fourier domain, cross-spectrum, first 26 s) from SQEN to RESQEN at the best lag, applies filter + gain + clip to the rest and correlates with the real RESQEN. Control: same with SQEN shifted 3 s. Then learns h again through the clipping (3 rounds: clipped samples replaced by the prediction)."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals"); from spec import load
from PIL import Image,ImageDraw
R=44100; a,b=[load(f,0,53)[:,0].astype(float) for f in sys.argv[1:3]]; n=min(len(a),len(b)); a,b=a[:n],b[:n]
def lagof(x,y,lo=-.06,hi=.06):
    N=1<<22; c=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(y,N))); r=np.r_[c[int(lo*R):],c[:int(hi*R)]]; k=np.abs(r).argmax(); return k+int(lo*R),r[k]/np.sqrt((x@x)*(y@y))
print("best shift of RESQEN against SQEN (samples; negative = RESQEN earlier)",lagof(b,a))
S=1599; N=16384; w=np.hanning(N); f=np.fft.rfftfreq(N,1/R); half=26*R
def frames(x,lo,hi): return np.array([np.fft.rfft(x[i:i+N]*w) for i in range(lo,hi-N,N//4)])
def learn(a,b,lo,hi):
    X,Y=frames(a,lo+S,hi),frames(b,lo,hi-S); m=min(len(X),len(Y)); X,Y=X[:m],Y[:m]; sx=(abs(X)**2).sum(0); return (Y*X.conj()).sum(0)/(sx+1e-4*sx.max()*0+1e-3*np.median(sx)), np.abs((Y*X.conj()).sum(0))/np.sqrt(sx*(abs(Y)**2).sum(0))
def apply(H,a):
    h=np.fft.irfft(H); h=np.roll(h,N//2)*np.hanning(N); M=1<<22; y=np.fft.irfft(np.fft.rfft(a,M)*np.fft.rfft(h,M))[N//2:][:n]; return np.r_[y[S:],np.zeros(S)],h   # y at RESQEN's clock
def score(p,b,s): return round(float(np.corrcoef(p[s],b[s])[0,1]),3)
tst=np.arange(half,n-S-N); c=.68; aa=a
for name,src in(("real pairing",a),("control: SQEN shifted 3 s",np.roll(a,3*R))):
    y=b.copy()
    for k in range(6):
        H,co=learn(src,y,0,half); p,h=apply(H,src); q=b; cl=np.abs(b)>.6; scale=1
        g=np.linspace(.5,8,31); cr=[np.corrcoef(np.clip(p[:half]*u,-c,c),b[:half])[0,1] for u in g]; u=g[int(np.argmax(cr))]
        print(name,"round",k,"gain",round(u,2),"corr on unseen half: filter only",score(p,b,tst),"filter+clip",score(np.clip(p*u,-c,c),b,tst),flush=True)
        y=np.where(cl&(np.abs(p*u)>c)&(np.sign(p)==np.sign(b)),p*u,b)
    if name[0]=="r": K=(H,h,co,p*u)
H,h,co,p=K; np.savez(sys.argv[3]+".npz",f=f,H=H,h=h)
for lo in np.geomspace(15,18000,40):
    q=(f>=lo)&(f<lo*1.2); print("%6.0f Hz gain %+6.1f dB  delay-free phase %4.0f  coherence %.2f"%(lo,20*np.log10(np.abs(H[q]).mean()),np.degrees(np.angle(H[q].sum())),co[q].mean()))
im=Image.new("RGB",(1500,760),"white"); d=ImageDraw.Draw(im); q=(f>10)&(f<18000); z=20*np.log10(abs(H[q])+1e-6); X=np.log(f[q]/10)/np.log(1800)*1440+40
d.line([(x,130-v*3) for x,v in zip(X,z)],fill="black"); d.text((4,4),"gain of the treatment, dB (gray lines 20 dB apart), 10 Hz to 18 kHz log",fill="red"); [d.line((40,130-v*3,1480,130-v*3),fill="#bbb") for v in(-20,0,20)]
for v in(20,50,100,200,500,1000,2000,5000,10000): x=np.log(v/10)/np.log(1800)*1440+40; d.text((x,235),str(v),fill="blue")
i=int(36.0*R); L=int(.1*R)
for r,(v,nm) in enumerate(((b,"RESQEN, real (unseen part)"),(np.clip(p,-c,c),"RESQEN, predicted from SQEN"))): d.line([(40+j*1440/L,340+r*170+0-90*v[i+j]) for j in range(L)],fill="black"); d.text((4,255+r*170),nm,fill="red")
im.save(sys.argv[3]+".png")
