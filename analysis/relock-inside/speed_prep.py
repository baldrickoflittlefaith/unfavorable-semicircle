"""Work folder for analysis/speed-matches.  python -B speed_prep.py WORK    (after restore.py)"""
import sys,os,glob,subprocess,numpy as np
from across import *
from scipy.signal import resample_poly
W=sys.argv[1]+"/"; O=W+"own/"; os.makedirs(O+"w",exist_ok=True); L=[]; C=[]
def put(k,x,nm):
    """x: samples x sides at 44,100"""
    y=resample_poly(x.astype("f8"),80,441,axis=0); y.astype("f2").tofile(O+"w/%s.f16"%k); d=float(np.abs(y[:,0]-y[:,-1]).max()); L.append("%s\t%.1f\t%d\t0\t%s"%(k,len(y)/8000,x.shape[1],nm)); C.append("%s\t%.3f\t%d\t%.5f\t8000"%(k,len(y)/8000,x.shape[1],d))
def restore(y,lim):
    K=int(len(y)/P)-1; a=np.round(E0+np.arange(K)*P+15).astype(int); lev=np.array([np.sqrt((y[i:i+570]**2).mean()) for i in a]); k=np.flatnonzero(lev>=lim); return np.concatenate([y[int(np.ceil(E0+i*P)):int(np.floor(S0+(i+1)*P))+1] for i in k])
R=np.fromfile(W+"restored.f32","<f4").reshape(-1,2); put("RESTORED",R,"RELOCK restored"); raw=load(W+"R.webm"); put("RAW",raw,"RELOCK as posted"); dead=np.load(W+"level.npy")<.026
F="one-offs/first-channel/"; T="one-offs/second-channel/"
for nm,f,ss in (("DELOCK",glob.glob(F+"*DELOCK*")[0],5),("RETIO",glob.glob(T+"RETIO*")[0],10),("LOCK",glob.glob(F+"*LOCK-P5*")[0],400)):
    y=load(f,ss,160)[:,0]; y=resample_poly(y.astype("f8"),3,2).astype("f4"); y*=.3/np.sqrt((y**2).mean()); N=int(len(y)*1.42); t=np.arange(N)-E0; k=np.floor(t/P).astype(int); on=(t-k*P<P-G)&~dead[np.clip(k+K0,0,None)]; n=min(on.sum(),len(y)); z=np.zeros(N,"f4"); i=np.flatnonzero(on)[:n]; z[i]=y[:n]; z=z[:i[-1]+1000]; z=np.clip(z,-1,1); s=np.stack([z,z],1).astype("<f4").tobytes(); o=W+"sp-"+nm
    subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar","44100","-ac","2","-i","-","-b:a","128k","-y",o+".mp3"],input=s,check=True); subprocess.run(["ffmpeg","-v","error","-i",o+".mp3","-c:a","libvorbis","-q:a","4","-y",o+".ogg"],check=True)
    q=load(o+".ogg")[:,0]; put("cut"+nm,q[:,None],"cut only "+nm); r=restore(q,.026); put("res"+nm,r[:,None],"cut and restored "+nm); print(nm,"slowed %.1f s, cut %.1f s, restored %.1f s"%(n/SR,len(q)/SR,len(r)/SR))
for l in open("analysis/side-difference/list.tsv"):
    r=l.rstrip("\n").split("\t")
    if 20<=float(r[1])<2400 and r[0]!="304c1dc1":
        ch=min(2,int(r[2])); x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",r[4],"-map","0:a:0","-ac",str(ch),"-ar","8000","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,ch)
        if np.abs(x).max()<1e-5: continue
        d=float(np.abs(x[:,0]-x[:,-1]).max())
        if ch==2 and d<=.002: x=x[:,:1]; ch=1
        x.astype("f2").tofile(O+"w/%s.f16"%r[0]); L.append("\t".join(r)); C.append("%s\t%.3f\t%d\t%.5f\t8000"%(r[0],len(x)/8000,ch,d))
open(O+"list.tsv","w").write("\n".join(L)+"\n"); open(O+"ch.tsv","w").write("\n".join(C)+"\n"); print("sounds",len(L))
