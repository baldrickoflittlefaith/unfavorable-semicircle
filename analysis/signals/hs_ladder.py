#!/usr/bin/env python3
"""The handshake's tones as a ladder of equal ratios. python3 -I hs_ladder.py OUT.png 'file|channel|start' ...
1 fits each steady tone by least squares on a sinusoid (free frequency) in the stretches where it is steady; 2 fits f = a*q^k; 3 compares with random sets of five tones; 4 on/off table every 40 ms: least-squares level of the ladder tones."""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit("/",1)[0]); from spec import load,pick
from PIL import Image,ImageDraw
R=44100; W=[(70,0,.13),(302,0,.13),(186,.24,.31),(492,.80,1.0),(114,.80,1.0),(186,.80,1.0),(302,.53,.64),(492,.53,.64)]
def fitf(x,f0):
    n=np.arange(len(x))/R; w=np.hanning(len(x)); g=np.arange(f0-8,f0+8,.02); p=np.abs([(x*w*np.exp(-2j*np.pi*f*n)).sum() for f in g]); return g[p.argmax()]
rng=np.random.default_rng(0); A={}
for j in sys.argv[2:]:
    f,c,t=j.split("|"); x=pick(load(f,float(t),1.05),c).astype(float); r=[(f0,a,b,round(float(fitf(x[int(a*R):int(b*R)],f0)),2)) for f0,a,b in W]; print(f.rsplit("/",1)[1][:12],t,r)
    for f0,a,b,v in r: A.setdefault(f0,[]).append((v,1/(b-a)**2))
m={k:np.average([v for v,_ in q],weights=[1/w for _,w in q]) for k,q in A.items()}; F=np.array([m[k] for k in sorted(m)]); k=np.arange(5); c=np.polyfit(k,np.log(F),1); e=np.log(F)-np.polyval(c,k); print("tones",F.round(2),"spread between copies",[round(float(np.std([v for v,_ in A[q]])),2) for q in sorted(A)]); print("ladder: ratio %.4f, start %.2f Hz, fitted"%(np.exp(c[0]),np.exp(c[1])),np.exp(np.polyval(c,k)).round(1),"worst miss %.2f %%"%(100*abs(e).max()))
q=np.sort(rng.uniform(np.log(F[0]),np.log(F[-1]),(400000,3)),1); L=np.column_stack([np.full(len(q),np.log(F[0])),q,np.full(len(q),np.log(F[-1]))]); H=np.column_stack([k,np.ones(5)]); res=L-(L@np.linalg.pinv(H).T)@H.T; print("chance that three random tones between the ends fit as well: %.1e"%((np.abs(res).max(1)<=abs(e).max()).mean()))
f,c,t=sys.argv[2].split("|"); x=pick(load(f,float(t),1.05),c).astype(float); G=np.exp(np.polyval(c0:=np.polyfit(k,np.log(F),1),np.arange(-2,5))); N=int(.04*R); T=np.arange(0,len(x)-N,N//4); M=[]
for i in T:
    n=np.arange(N)/R; B=np.column_stack([u for g in G for u in(np.cos(2*np.pi*g*n),np.sin(2*np.pi*g*n))]+[np.ones(N)]); s=np.linalg.lstsq(B,x[i:i+N],rcond=None)[0]; M.append(np.hypot(s[0:14:2],s[1:14:2]))
M=np.array(M).T; print("Hz",G.round(1)); im=Image.new("RGB",(1200,360),"white"); d=ImageDraw.Draw(im); wd=1100/M.shape[1]
for r in range(7):
    for q in range(M.shape[1]): v=int(255*(1-min(1,M[r,q]/M.max()))); d.rectangle((90+q*wd,300-r*42,90+(q+1)*wd,338-r*42),fill=(v,v,v))
    d.text((8,312-r*42),"%.1f Hz"%G[r],fill="black"); print("%6.1f"%G[r]," ".join("%2d"%round(10*a/M.max()) for a in M[r,::4]))
for s in range(11): d.text((90+s*.1*R/(N//4)*wd,343),"%.1f"%(s/10),fill="blue")
im.save(sys.argv[1])
