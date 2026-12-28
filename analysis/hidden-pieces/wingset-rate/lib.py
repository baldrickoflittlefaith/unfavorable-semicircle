"""lib.py : reading, made sounds and measures for CHECKS.txt"""
import os,sys,subprocess,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent; P=H.parents[2]; sys.path.insert(0,str(P/"analysis/hidden-pieces"))
from sounds import read,table
from foldp import curves
from fractions import Fraction
from scipy.fft import rfft,next_fast_len
from scipy.signal import butter,sosfiltfilt,hilbert,resample_poly
SR=44100; T=142.7; n=int(T*SR); L0=1853.; F0=SR/L0; tab={r[0]:r for r in table()}
BAND={"100-400":(100,400),"400-1600":(400,1600),"1600-6000":(1600,6000),"6000-12000":(6000,12000),"12000-16000":(12000,16000)}
coder=lambda p:any(abs(p/b-float(Fraction(p/b).limit_denominator(16)))<.0004 for b in (576,1024))
q=np.random.default_rng(7).uniform(L0*.8,L0*1.2,4000); NUL=np.array([p for p in q if abs(p-L0)>3 and not coder(p)])[:2000]; LEN=np.r_[L0,NUL]
class Lines:
    """power of lines in v (rate r) over the median within 0.4 Hz"""
    def __init__(s,v,r):
        m=len(v); N=next_fast_len((4 if m<7e6 else 2)*m,real=True); w=np.hanning(m).astype("f4"); y=v.astype("f4"); y-=y.mean(); y*=w; y=rfft(y,N,overwrite_x=True); s.S=y.real**2+y.imag**2; del y; s.d=r/N; c=int(.4/s.d); s.st=max(1,c//100); s.o=np.r_[-c:-int(.05/s.d):s.st,int(.05/s.d):c:s.st]
    def at(s,f):
        f=np.asarray(f,float); i=np.rint(f/s.d).astype(int); out=np.zeros(f.shape); flat=i.ravel(); r=out.ravel()
        for a in range(0,len(flat),4000): j=flat[a:a+4000]; b=np.median(s.S[np.clip(j[:,None]+s.o,1,len(s.S)-1)],1)/np.log(2)+1e-30; r[a:a+4000]=s.S[np.minimum(j,len(s.S)-1)]/b
        return r.reshape(f.shape)
def comb(l,h): return l.at((SR/LEN)[:,None]*np.asarray(h)).sum(1)
def rank(a): return int((a[1:]>=a[0]).sum())
def load(f,sr,ch): return read(f,0,600,ch,sr)[0].astype(float)
def measure(x,sr):
    C=curves(x,sr); M={k:comb(Lines(v,sr/16),range(1,6)) for k,v in C.items()}; A=np.max(list(M.values()),0); b=max(M,key=lambda k:M[k][0]); l=Lines(x,sr); Wl=comb(l,range(1,17))
    if b in BAND: lo,hi=BAND[b]; hs=np.arange(int(np.ceil(lo/F0)),int(hi/F0)+1); Wb=comb(l,hs) if len(hs)<=60 else comb(l,hs[np.linspace(0,len(hs)-1,60).astype(int)])
    else: Wb=Wl
    o=[l.at(F0*h) for h in range(1,17)]; del l; z=hilbert(sosfiltfilt(butter(3,[100,400],"band",fs=sr,output="sos"),x)[::16]); p=np.unwrap(np.angle(z)); k=np.log(np.abs(np.diff(p,2))+1e-3); K=comb(Lines(k,sr/16),range(1,6))
    return dict(curve=b,M=A[0],Mr=rank(A),M100=M["100-400"][0],M100r=rank(M["100-400"]),Wlow=Wl[0],Wlr=rank(Wl),Wband=Wb[0],Wbr=rank(Wb),K=K[0],Kr=rank(K),each={k:(round(float(v[0]),1),rank(v)) for k,v in M.items()},lines=[round(float(q),1) for q in o]),C
# ---- made sounds
A_,F_,S_=3706,352,661; L_=1853
def lay(y,step=A_):
    out=np.zeros(n+4*L_); w=np.linspace(0,1,F_); pos=S_; o=0; tail=None
    while o+L_+F_<len(out):
        c=pos
        if tail is not None: seg=y[pos-S_:pos+S_+F_]; r=np.correlate(seg,tail,"valid"); e=np.convolve(seg**2,np.ones(F_),"valid"); c=pos-S_+int((r/np.sqrt(e+1e-9)).argmax())
        g=y[c:c+L_+F_].copy()
        if len(g)<L_+F_: break
        if tail is not None: g[:F_]=g[:F_]*w+tail*(1-w)
        out[o:o+L_]=g[:L_]; tail=g[L_:]; o+=L_; pos+=step
    assert o>=n; return out[:n]
def src(k,d):
    r=tab[k]; x=read(P/r[5],600 if k in("one-offs/harvest","one-offs/holdout") else 0,d,1,SR)[0].astype(float); return np.tile(x,int(np.ceil(d*SR/len(x))))[:int(d*SR)]
unit=lambda x:x/x.std(); hard=lambda x:np.clip(unit(x),-.3,.3)/.3
def save(x,name):
    x=(x/np.abs(x).max()*.96).astype("<f4"); m=H/"made"/(name+".mp3"); raw=["-f","f32le","-ar",str(SR),"-ac","1","-i","-"]
    subprocess.run(["ffmpeg","-v","error","-y","-threads","1",*raw,"-c:a","libmp3lame","-b:a","128k",str(m)],input=x.tobytes(),check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-threads","1","-i",str(m),"-c:a","libvorbis","-b:a","108k",str(m.with_suffix(".webm"))],check=True); m.unlink()
