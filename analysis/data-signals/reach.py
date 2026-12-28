"""How far the detectors reach. python reach.py REALDIR OWNDIR WORK OUT.tsv [speeds]: every control at every speed and compression; prints one line for each."""
import sys,os,glob,subprocess,time,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import levels
from scipy.signal import resample_poly
from fractions import Fraction
real,own,work,out=sys.argv[1:5];SP=[float(v) for v in (sys.argv[5] if len(sys.argv)>5 else ".0625,.125,.25,.37,.5,.71,1,1.37,2,2.9,4,8,16").split(",")]
CUT={"tape_c64":(16,30),"sstv_iss":(0,30),"sstv1":(0,30),"sstv2":(0,30),"morse2":(0,30)}
CODEC={"none":None,"vorbis64":("libvorbis","64k","webm"),"vorbis128":("libvorbis","128k","webm"),"aac64":("aac","64k","m4a"),"aac128":("aac","128k","m4a"),"opus64":("libopus","64k","webm")}
def read(f,ss=0,t=60):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",f,"-t",str(t),"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32)
def speed(x,s):
    if s==1:return x
    q=Fraction(1/s).limit_denominator(100);return resample_poly(x,q.numerator,q.denominator).astype(np.float32)
def code(x,c):
    if not CODEC[c]:return x
    a,b,e=CODEC[c];f=f"{work}/t.{e}";y=np.repeat(x.astype(np.float32),2).tobytes()
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","f32le","-ar","44100","-ac","2","-i","-","-c:a",a,"-b:a",b,f],input=y,check=True);return read(f,0,100000)
def look(x,s):
    k=np.log2(s);lv=sorted({2.**np.clip(np.floor(k),-4,4),2.**np.clip(np.ceil(k),-4,4)});r=[]
    for sp,t0,f in levels.each(x,lv):r+=[(sp,t0)+v for v in f]
    return r
if __name__=="__main__":
    os.makedirs(work,exist_ok=True);C=[]
    for d in sorted(glob.glob(real+"/*")):
        n=os.path.basename(d)
        if n!="hffax":C.append(("real",n,read(glob.glob(d+"/a.*")[0],*CUT.get(n,(0,45)))))
    for f in sorted(glob.glob(own+"/ours__*.npy")):C.append(("ours",f.split("ours__")[1][:-4],np.load(f)[:30*44100]))
    done={tuple(l.split("\t")[1:4]) for l in open(out)} if os.path.exists(out) else set();o=open(out,"a")
    for s in SP:
        for w,n,x in C:
            if all((n,str(s),c) in done for c in CODEC if c!="opus64"):continue
            y=speed(x,s);y=y/np.abs(y).max()*.5
            for c in CODEC:
                if c=="opus64" and s!=1:continue
                if (n,str(s),c) in done:continue
                t=time.time();r=look(code(y,c),s);H={};L={}
                for _,_,k,h,q,d in r:
                    D=H if h=="HIT" else L
                    if k not in D or q>D[k]:D[k]=q
                f=lambda D:"; ".join(f"{k} {v}" for k,v in sorted(D.items()));o.write("\t".join((w,n,str(s),c,f(H),f(L),f"{time.time()-t:.1f}"))+"\n");o.flush()
