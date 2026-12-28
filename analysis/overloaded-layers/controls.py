"""Controls A (ordinary soundtracks) and B (our own mixtures) for rules H, S, T.  python -B controls.py WORK > controls.txt"""
import os,sys,subprocess,numpy as np; from scipy.signal import resample; from hlib import *
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"
def dec(f,t=None,d=None,rate=SR): a=["-ss",str(t),"-t",str(d)] if t is not None else []; return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error",*a,"-i",f if f[0]=="/" else P+f,"-map","0:a:0","-af","pan=mono|c0=c0","-ar",str(rate),"-f","f32le","-"],capture_output=True).stdout,"f4").astype(float)
def rules(x): return H(x[:2*SR])[0],Srule(x[:2*SR])[0],T(x)[0][0]
if "B" not in sys.argv[2:]:
    L=[l.rstrip("\n").split("\t") for l in open(P+"analysis/depth-elsewhere/list.tsv")]; L=[l for l in L if float(l[1])>=20 and not any(k in l[4].upper() for k in ("JALV","HARVEST","DUAL","RAPID","FOLD"))]; L=[L[i] for i in np.linspace(0,len(L)-1,40).astype(int)]; tot=np.zeros(3); n=0
    print("CONTROL A: stretches that pass H, S, T of those with sound")
    for l in L:
        c=np.zeros(3,int); m=0; ks=set()
        for t in np.linspace(0,max(0,float(l[1])-20.5),10):
            x=dec(l[4],round(t,2),20)
            if len(x)<5*SR or rng(x[:2*SR])<.005 or rng(x)<.005: continue
            r=rules(x); m+=1; c+=np.array(r)>0; ks|={"HST"[i]+str(k) for i,k in enumerate(r) if k}
        tot+=c; n+=m; print("  %-34s %s of %d %s"%(l[4].split("/")[-1][:34],c,m," ".join(sorted(ks))),flush=True)
    print("  all: H %.1f%%, S %.1f%%, T %.1f%% of %d stretches"%(*(100*tot/n),n),flush=True)
if "A" not in sys.argv[2:]:
    print("CONTROL B, ours: k found by H, S, T in 6 stretches; true heights in brackets"); two=lambda x:np.where(x>=np.median(x),1.,-1.)
    a=dec("one-offs/second-channel/RETIO-80pIrtSdFsU.webm",60,70,48000); b=dec("stabilitory-newing-BROTHER/⊕ BROTHER 12-zTUenulqeQ0.webm",60,70,48000); n=min(len(a),len(b)); A,B=two(a[:n]),two(b[:n])
    for sl in (51.4155,8,2.05,1.0):
        m=int(min(n,125*48000/sl))
        for nm,s,k in (("one sound",A,2),("sum, 1 to 1",A+B,3),("sum, 1 to 1/2",A+B/2,4),("sum, 1 to 1/4",A+B/4,4),("sum 1 to 1, cut again",np.clip(1.5*(a[:n]/a.std()+b[:n]/b.std())*8,-1,1),2)):
            s=s[:m]/np.abs(s[:m]).max()*.94; y=resample(s,int(m*sl*SR/48000)); (np.clip(y,-1,1)*32767).astype("i2").tofile(W+"c.s16")
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","s16le","-ar","44100","-ac","1","-i",W+"c.s16","-c:a","libvorbis","-b:a","80k",W+"c.ogg"],check=True); z=dec(W+"c.ogg"); r=[rules(z[i:i+20*SR]) for i in np.linspace(0,len(z)-20*SR-10,6).astype(int)]
            print("  slowed %7.4f, %-22s (%d): H %s  S %s  T %s"%(sl,nm,k,*["".join(str(q[j]) for q in r) for j in range(3)]),flush=True)
