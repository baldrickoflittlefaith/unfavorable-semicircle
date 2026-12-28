#!/usr/bin/env python3
"""How were SQEN and RESQEN treated? python3 -I sqen_edges.py SQEN.mp4 RESQEN.webm OUT.png
1 finds SQEN's sharp jumps; averages RESQEN around them (sign-corrected) = the treatment's response to a step. 2 cross-spectrum: gain and coherence per band. 3 spacing of jumps."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals"); from spec import load
from PIL import Image,ImageDraw
R=44100; a,b=[load(f,0,53)[:,0].astype(float) for f in sys.argv[1:3]]
for n,x in(("SQEN",a),("RESQEN",b)): h=np.histogram(x,60); k=np.argsort(-h[0])[:6]; print(n,"range %.3f..%.3f"%(x.min(),x.max()),"commonest levels",[(round(float(h[1][i]+(h[1][1]-h[1][0])/2),2),int(h[0][i])) for i in sorted(k)])
def edges(x,w=6,th=.3,gap=60):
    d=x[w:]-x[:-w]; e=[]; i=0
    q=np.flatnonzero(np.abs(d)>th)
    last=-10**9
    for g in np.split(q,np.flatnonzero(np.diff(q)>1)+1):
        if len(g)==0: continue
        k=g[np.abs(d[g]).argmax()]
        if k-last>gap: e.append((k+w//2,np.sign(d[k]),abs(d[k]))); last=k
    return e
E=edges(a); G=edges(b); print("jumps SQEN",len(E),"RESQEN",len(G)); t=np.array([e[0] for e in E]); dt=np.diff(t)/R*1000; h=np.histogram(dt,np.arange(0,60,2)); print("gaps between SQEN jumps, ms (2 ms bins)",h[0])
L=int(.12*R); best=[]
iso=[e for i,e in enumerate(E) if L<e[0]<len(b)-L]
m=np.zeros(2*L); mb=np.zeros(2*L)
for k,s,_ in iso: m+=s*a[k-L:k+L]; mb+=s*b[k-L:k+L]
m/=len(iso); mb/=len(iso); o=mb.argmax(),mb.argmin(); print("average of",len(iso),"RESQEN extremes at ms",[round((i-L)/R*1000,2) for i in o],mb.max(),mb.min())
im=Image.new("RGB",(1500,760),"white"); d=ImageDraw.Draw(im)
for r,(v,nm) in enumerate(((m,"SQEN around its own jumps"),(mb,"RESQEN around SQEN's jumps"),(mb[int(L+.016*R):int(L+.056*R)],"same, 16 to 56 ms after"))):
    s=250/ (np.abs(v).max()*2+1e-9); d.line([(i*1500/len(v),r*250+125-y*s*.95) for i,y in enumerate(v)],fill="black"); d.text((4,r*250+4),nm,fill="red")
im.save(sys.argv[3])
N=8192; lag=int(round(.036*R)); w=np.hanning(N); X=[];Y=[]
for i in range(0,len(a)-N-lag,N//2): X.append(np.fft.rfft(a[i:i+N]*w)); Y.append(np.fft.rfft(b[i+lag:i+lag+N]*w))
X,Y=np.array(X),np.array(Y); f=np.fft.rfftfreq(N,1/R); C=(Y*np.conj(X)); pr=[]
for lo in np.geomspace(20,16000,32):
    q=(f>=lo)&(f<lo*1.235)
    c=C[:,q].sum(0); co=np.mean(np.abs(c)/np.sqrt((np.abs(X[:,q])**2).sum(0)*(np.abs(Y[:,q])**2).sum(0))); gl=10*np.log10((np.abs(Y[:,q])**2).sum()/(np.abs(X[:,q])**2).sum()); pr.append("%5.0f Hz coherence %.2f power ratio %+.1f dB phase %s"%(lo,co,gl,np.degrees(np.angle(c))[:4].round().astype(int)))
print("\n".join(pr))
