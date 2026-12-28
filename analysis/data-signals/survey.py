"""Runs the detectors over whole soundtracks. python survey.py LIST.tsv OUTDIR [LOWEST HIGHEST speed]   LIST: key, seconds, channels, -, path. One .json for each file; finished files are skipped.
Left, right (when it differs) and left minus right (likewise), at 9 speeds from 1/16 to 16."""
import sys,os,json,time,subprocess,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import det
from levels import HB
from scipy.signal import oaconvolve
BL,HOP,SEC=24.,16.,64
class Halver:
    def __init__(s):s.t=np.zeros(62,np.float32);s.o=0
    def __call__(s,x):
        if not len(x):return x
        y=np.concatenate([s.t,x]);s.t=y[-62:];z=oaconvolve(y,HB,"valid").astype(np.float32);r=z[s.o::2];s.o=(s.o-len(z))%2;return r
class Chan:
    def __init__(s,sp):s.sp=sp;s.h=[Halver() for _ in range(6)];s.buf={k:np.zeros(0,np.float32) for k in sp};s.n={k:0 for k in sp};s.blocks=0
    def feed(s,x,end=False):
        lv={4:x};y=x;k=4
        for h in s.h:
            y=h(y);k/=2;lv[k]=y
            if k<=min(s.sp):break
        for sp in s.sp:
            b=np.concatenate([s.buf[sp],lv[min(sp,4)]]);R=11025*4/max(sp,4) if sp>4 else 11025.;n=int(BL*R);h=int(HOP*R)
            while len(b)>=n or (end and len(b)>R*1.5):
                q=b[:n]
                if np.abs(q).max()>1e-4:
                    s.blocks+=1
                    for f in det.analyse(q,R,True):yield sp,round(s.n[sp]/(R*sp),2),f
                b=b[h:];s.n[sp]+=h
                if len(b)<n-h and end:break
            s.buf[sp]=b
def scan(f,sp,maxs=1e9):
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac","2","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE);C={};out={};pos=0;act=0;cnt={}
    def add(c,it):
        for s,t,(k,h,q,d) in it:
            key=f"{c}|{s:g}|{k}|{h}";cnt[key]=cnt.get(key,0)+1;v=out.setdefault(key,[]);v.append((q,t,d))
            if len(v)>40:v.sort(key=lambda a:-a[0]);del v[12:]
    while pos<maxs:
        d=p.stdout.read(SEC*44100*8);x=np.frombuffer(d[:len(d)//8*8],np.float32).reshape(-1,2)
        if not len(x):break
        two=np.abs(x[:,0]-x[:,1]).max()>2e-3;act+=float(np.abs(x).max(1).reshape(-1)[:len(x)//4410*4410].reshape(-1,4410).max(1).__gt__(3e-4).sum()/10)
        for c in "LRD":
            y={"L":x[:,0],"R":x[:,1],"D":x[:,0]-x[:,1]}[c]
            if c!="L" and c not in C and not two:continue
            if c not in C:
                C[c]=Chan([s for s in sp if c!='D' or s<=4])
                for s in C[c].sp:C[c].n[s]=C["L"].n[s]+0;m=len(C["L"].buf[s]);C[c].buf[s]=np.zeros(m,np.float32)
            add(c,C[c].feed(y))
        pos+=len(x)/44100
    for c in C:add(c,C[c].feed(np.zeros(0,np.float32),True))
    p.kill()
    for v in out.values():v.sort(key=lambda a:-a[0]);del v[12:]
    return {"file":f,"seconds":round(pos,1),"sound":round(act,1),"channels":"".join(C),"blocks":sum(c.blocks for c in C.values()),"count":cnt,"best":out}
if __name__=="__main__":
    lo,hi=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (.0625,16.);sp=[s for s in(16.,8.,4.,2.,1.,.5,.25,.125,.0625) if lo<=s<=hi];os.makedirs(sys.argv[2],exist_ok=True)
    for l in open(sys.argv[1]):
        a=l.rstrip("\n").split("\t");o=f"{sys.argv[2]}/{a[0]}.json"
        if os.path.exists(o):continue
        t=time.time()
        try:r=scan(a[4],sp)
        except Exception as e:print("FAILED",a[0],repr(e)[:200],flush=True);continue
        r["key"]=a[0];r["took"]=round(time.time()-t,1);json.dump(r,open(o+".part","w"),default=float);os.rename(o+".part",o);print(a[0],a[1],r["sound"],r["blocks"],r["took"],sum(v for k,v in r["count"].items() if k.endswith("HIT")),flush=True)
