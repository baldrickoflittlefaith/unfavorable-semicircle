#!/usr/bin/env python3
"""HARVEST's three passages, aligned and averaged. python3 -I harvest_avg.py HARVEST.webm OUTPREFIX
Exact alignment (44.1 kHz) at the handshake; then correlation in fixed alignment (+-1 ms) of 0.5 s windows, -60..+130 s, against the same windows taken 7.3 s out of step (control). Averages the common stretch, splits it into common and private parts, saves sound and spectrograms."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,wave,subprocess,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals"); from PIL import Image,ImageDraw
R=44100; T=[3424.61,7957.599,10543.0546]; A,B=-60,130; S=[]
for t in T:
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",str(t+A),"-t",str(B-A),"-i",sys.argv[1],"-map","0:a:0","-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); S.append(x)
def bp(x,a=60,b=6000): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F[(f<a)|(f>b)]=0; return np.fft.irfft(F,len(x))
S=[bp(x) for x in S]; o=int(-A*R)
def lag(p,q,m): r=np.correlate(q,p,"valid"); return int(np.abs(r).argmax())-m
m=int(.01*R); L=int(.45*R); sh=[0]+[lag(S[0][o:o+L],S[k][o-m:o+L+m],m) for k in(1,2)]; print("extra shifts, samples",sh); n=min(len(x) for x in S)-2*m; S=[S[k][m+sh[k]:m+sh[k]+n] for k in range(3)]; o-=m
W=int(.5*R); q=44
def cc(p,z): r=np.abs(np.correlate(z,p,"valid")); return r.max()/np.sqrt((p@p)*(z@z)+1e-9)
tab=[]; off=int(7.3*R)
for i in range(off+q,n-W-q-off,W):
    row=[(i-o)/R]
    for a,b in((0,1),(0,2),(1,2)): row+=[cc(S[a][i:i+W],S[b][i-q:i+W+q]),cc(S[a][i:i+W],S[b][i+off-q:i+off+W+q])]
    tab.append(row)
tab=np.array(tab); print("control (out of step): median %.2f, 99 %% %.2f, max %.2f"%(np.median(tab[:,2::2]),np.quantile(tab[:,2::2],.99),tab[:,2::2].max())); th=np.quantile(tab[:,2::2],.99); np.savetxt(sys.argv[2]+".tsv",tab,fmt="%.3f",delimiter="\t",header="seconds from handshake; pair 1-2, its control; pair 1-3, control; pair 2-3, control")
for k,nm in((1,"1-2"),(3,"1-3"),(5,"2-3")): print(nm,"windows over the control's 99 %:",int((tab[:,k]>th).sum()),"of",len(tab)," runs:",[(round(tab[g[0],0],1),round(tab[g[-1],0]+.5,1),round(float(np.median(tab[g,k])),2)) for g in np.split(np.flatnonzero(tab[:,k]>th),np.flatnonzero(np.diff(np.flatnonzero(tab[:,k]>th))>1)+1) if len(g)>=3])
a,b=o-32*R,o+int(3*R); C=[x[a:b] for x in S]; M=sum(C)/3; D=[c-M for c in C]; print("levels rms: copies",[round(c.std(),4) for c in C],"average %.4f"%M.std(),"private parts",[round(v.std(),4) for v in D])
im=Image.new("RGB",(1500,5*230),"white"); d=ImageDraw.Draw(im); N=2048
for i,(v,l) in enumerate(((C[0],"passage 1, 3392.6 to 3427.6 s"),(C[1],"passage 2"),(C[2],"passage 3"),(M,"average of the three"),(D[0],"passage 1 minus the average"))):
    g=20*np.log10(np.array([np.abs(np.fft.rfft(v[j:j+N]*np.hanning(N)))[:186] for j in range(0,len(v)-N,1050)]).T+1e-3); hi=42; im.paste(Image.fromarray((255*(1-np.clip((g[::-1]-hi+50)/50,0,1))).astype(np.uint8)).resize((1490,205)),(5,i*230+16)); d.text((8,i*230+2),l+"   0 to 4000 Hz",fill="red")
im.save(sys.argv[2]+".png")
for nm,v in(("average",M),("private1",D[0])):
    g=wave.open(sys.argv[2]+"_"+nm+".wav","wb"); g.setnchannels(1); g.setsampwidth(2); g.setframerate(R); g.writeframes((np.clip(v/np.abs(M).max()*.9,-1,1)*32000).astype("<i2").tobytes()); g.close()
