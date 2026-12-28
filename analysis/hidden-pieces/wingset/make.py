"""make.py : the made sounds of CHECKS.txt -> made/{J,N,X}_name.webm"""
import sys,subprocess,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent; P=H.parents[2]; sys.path.insert(0,str(P/"analysis/hidden-pieces"))
from sounds import read,table
from scipy.signal import resample_poly
SR=44100; T=142.7; n=int(T*SR); tab={r[0]:r for r in table()}; L,F,A,S=1853,352,3706,661
def lay(y):
    out=np.zeros(n+4*L); w=np.linspace(0,1,F); pos=S; o=0; tail=None
    while o+L+F<len(out):
        c=pos
        if tail is not None:
            seg=y[pos-S:pos+S+F]; r=np.correlate(seg,tail,"valid"); e=np.convolve(seg**2,np.ones(F),"valid"); c=pos-S+int((r/np.sqrt(e+1e-9)).argmax())
        g=y[c:c+L+F].copy()
        if len(g)<L+F: break
        if tail is not None: g[:F]=g[:F]*w+tail*(1-w)
        out[o:o+L]=g[:L]; tail=g[L:]; o+=L; pos+=A
    assert o>=n; return out[:n]
def save(x,name):
    x=(x/np.abs(x).max()*.96).astype("<f4"); m=H/"made"/(name+".mp3"); raw=["-f","f32le","-ar",str(SR),"-ac","1","-i","-"]
    subprocess.run(["ffmpeg","-v","error","-y",*raw,"-c:a","libmp3lame","-b:a","128k",str(m)],input=x.tobytes(),check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(m),"-c:a","libvorbis","-b:a","108k",str(m.with_suffix(".webm"))],check=True); m.unlink()
def src(k,d):
    r=tab[k]; x=read(P/r[5],600 if k in("one-offs/harvest","one-offs/holdout") else 0,d,1,SR)[0].astype(float); return np.tile(x,int(np.ceil(d*SR/len(x))))[:int(d*SR)]
unit=lambda x:x/x.std()
for k in ["one-offs/"+q for q in "harvest love redloc lone crem holdout delock".split()]+["brine/3","brother/0","one-offs/wingset"]:
    x=src(k,150); slow=resample_poly(x,2,1); nm=k.split("/")[-1] if k.startswith("one") else k.replace("/","-")
    j=lay(slow); save(j,"J_"+nm); save(slow[:n],"N_"+nm)
    o=src("one-offs/love" if nm=="redloc" else "one-offs/redloc",T)[:n]; save(np.clip(unit(j)+unit(o),-1.5,1.5),"X_"+nm); print(nm,round(x.std(),4),flush=True)
