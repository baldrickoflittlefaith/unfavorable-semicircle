"""The handshake beside real modem and fax recordings, at 1/16 to 16 times the speed, forwards and backwards. python handshake.py ZUFCHOVIDEO REALDIR LIST.tsv WORK OUT.tsv
pattern = likeness of the pictures (loudness over pitch and time, 64 pitch steps from 60 to 3,500 Hz) at the best speed and place; wave = likeness of the waves of its best quarter second (pitches 60 to 3,500 Hz)."""
import sys,os,glob,subprocess,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from scipy.signal import resample_poly,butter,sosfiltfilt,fftconvolve
import scipy.fft as sf
R=11025;zuf,real,lst,work,out=sys.argv[1:6];HS="zufcho cab lone mul 574016 depth jalvinsach harvest rapid fold moth dual ddr run upright nil".split()
def read(f,ss=0,t=30,ch=None):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",f,"-t",str(t)]+(["-af",f"pan=mono|c0={ch}"] if ch else ["-ac","1"])+["-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32)
sos=butter(4,[60,3500],"band",fs=R,output="sos")
def rs(x,s):q=Fraction(1/s).limit_denominator(60 if abs(np.log2(s))<3 else 200);return resample_poly(x,q.numerator,q.denominator).astype(np.float32)
W=512;H=128;fr=np.fft.rfftfreq(2048,1/R);ed=np.exp(np.linspace(np.log(60),np.log(3500),65));ix=np.searchsorted(fr,ed)
def pic(x):
    X=np.lib.stride_tricks.sliding_window_view(x,W)[::H]*np.hanning(W).astype(np.float32);P=sf.rfft(X,2048);P=P.real**2+P.imag**2;c=np.concatenate([np.zeros((len(P),1)),np.cumsum(P,1)],1);b=(c[:,np.maximum(ix[1:],ix[:-1]+1)]-c[:,ix[:-1]])/np.maximum(1,ix[1:]-ix[:-1]);return 10*np.log10(b+1e-12)
def match(A,B):                                   # A frames x bands slid along B
    n,m=A.shape
    if len(B)<n:return 0,0
    top=np.percentile(B,99.5);B=np.maximum(B,top-45);a=np.maximum(A,np.percentile(A,99.5)-45);a=a-a.mean();c=sum(fftconvolve(B[:,k],a[::-1,k],"valid") for k in range(m))
    s1=np.concatenate([[0],np.cumsum(B.sum(1))]);s2=np.concatenate([[0],np.cumsum((B*B).sum(1))]);u=s1[n:]-s1[:-n];v=s2[n:]-s2[:-n]-u*u/(n*m);q=c/np.sqrt(np.maximum(v,1e-3*v.max()+1e-9)*(a*a).sum());i=int(q.argmax());return float(q[i]),i*H/R
def wavefit(p,x):
    n=len(p)
    if len(x)<n:return 0
    q=p-p.mean();c=np.abs(fftconvolve(x,q[::-1],"valid"));e=np.concatenate([[0],np.cumsum(x.astype(float)**2)]);e=e[n:]-e[:-n];return float((c/np.sqrt(np.maximum(e,1e-2*e.max()+1e-12)*(q*q).sum())).max())
SP=2.**np.arange(-4,4.001,1/24);SW=2.**np.arange(-4,4.0001,1/120)
def test(ref,x):
    x=x/(np.abs(x).max()+1e-9);best=(0,);A=pic(ref+1e-5*rng.standard_normal(len(ref)));Ab=pic(ref[::-1]+1e-5*rng.standard_normal(len(ref)))
    for s in SP:
        y=rs(x,1/s) if s!=1 else x
        if len(y)<len(ref):continue
        B=pic(y+1e-5*rng.standard_normal(len(y)).astype(np.float32))
        for d,a in(("forwards",A),("backwards",Ab)):
            v,t=match(a,B)
            if v>best[0]:best=(v,s,d,t/s)
    w=(0,);n=len(ref)//4;xf=sosfiltfilt(sos,x).astype(np.float32)
    for s in SW:                                  # here the reference changes speed, in quarters
        z=rs(ref,s)
        for k in range(4):
            p=z[k*len(z)//4:(k+1)*len(z)//4]
            if len(p)<150:continue
            if len(p)>len(xf):continue
            for d,q in(("forwards",p),("backwards",p[::-1])):
                v=wavefit(q,xf)
                if v>w[0]:w=(v,s,d,k+1)
    return best,w
if __name__=="__main__":
    rng=np.random.default_rng(0);os.makedirs(work,exist_ok=True);ref=read(zuf,2.81,.98,"FR");ref=sosfiltfilt(sos,ref/np.abs(ref).max()).astype(np.float32);J=[]
    for n in "dial1 dial2 dial3 dial14400 dial33600 fax1 fax3".split():J.append(("real",n,ref,read(glob.glob(f"{real}/{n}/a.*")[0],0,36)))
    d2=read(glob.glob(real+"/dial2/a.*")[0]);kn=sosfiltfilt(sos,d2[int(10.6*R):int(11.58*R)]).astype(np.float32);hid=rs(d2,1.7)[::-1].astype(np.float32);f=work+"/k.webm"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","f32le","-ar",str(R),"-ac","1","-i","-","-ar","44100","-c:a","libvorbis","-b:a","64k",f],input=hid.tobytes(),check=True);J.append(("known","a second of dial2 in dial2, 1.7 times as fast, backwards, 64 kbit/s",kn,read(f)))
    J.append(("known","the handshake in LONE",ref,None));L=[l.rstrip("\n").split("\t") for l in open(lst)];lone=[l[4] for l in L if "LONE" in l[4]][0];J[-1]=J[-1][:3]+(read(lone,0,30),)
    U=[l for l in L if not any(h in os.path.basename(l[4]).lower() for h in HS) and float(l[1])>40];seen=set();k=0
    for i in rng.permutation(len(U)):
        l=U[i];nm=os.path.basename(l[4]).replace("♐","");ser="".join(c for c in nm.split("-")[0] if c.isalpha())[:6]
        if ser in seen:continue
        x=read(l[4],min(float(l[1])*.3,300),27)
        if len(x)<20*R or x.std()<.003:continue
        seen.add(ser);J.append(("unrelated",nm[:40],ref,x));k+=1
        if k>=40:break
    for l in open(sys.argv[6]):J.append(("unrelated, music or speech",l.split("\t")[0],ref,read(l.rstrip("\n").split("\t")[4],30,27)))
    o=open(out,"w")
    for w,n,a,x in J:
        b,v=test(a,x);o.write(f"{w}\t{n}\t{len(x)/R:.1f}\t{b[0]:.3f}\t{b[1]:.3f}\t{b[2]}\t{b[3]:.2f}\t{v[0]:.3f}\t{v[1]:.3f}\t{v[2]}\tquarter {v[3]}\n");o.flush()
