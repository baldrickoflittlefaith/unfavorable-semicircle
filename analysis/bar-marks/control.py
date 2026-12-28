"""Own videos with a known cause.   PY -B analysis/bar-marks/control.py WORK KIND PART(trial|calib|count) > ...   one line of measures a case"""
import sys,json; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import *; import make
W,kind,part=sys.argv[1:4]; T7,S7,sh=table(np.load(W+"/marks.npz")); cod,h,m,crf=dict(rate=("vp8",1,16384,27),belt=("h264",2,16500,25))[kind]; TX=text_codes(); bright=T7[sh].mean(1); bright=(bright-bright.mean())/bright.std()
make.CODEC["h264fine"]=["-c:v","libx264","-crf","8","-profile:v","baseline","-x264-params","threads=1:lookahead_threads=1"]
y=np.load(f"{W}/{kind}.y.npy",mmap_mode="r"); y=y[:m] if kind=="rate" else y[5500*4:5500*4+m]; b,l=places(np.asarray(y,np.float32)/64)
jobs=dict(trial=[(c,j) for c in "ABCE" for j in range(3)],calib=[("D",j) for j in range(10)],count=[(c,j) for c in "ABCDEN" for j in range(5)])[part]; base=dict(trial=1000,calib=2000,count=3000)[part]+(500 if kind=="belt" else 0)
for c,j in jobs:
    r=np.random.default_rng(base+100*"ABCDEN".index(c)+j); o,m0=order(c,m,r,TX,bright); fine=c=="N"; make.CODEC["g"]=["-c:v","libx264","-crf","12" if fine else str(crf),"-preset","medium","-x264-params","threads=1:lookahead_threads=1"]; p=f"{W}/{kind}-{part}"
    y1=squeeze(draw(b,l,o,T7,S7,sh,26.),"g",p+"-1",h)[0]/64.; g,by=squeeze(y1,cod+"fine" if fine else cod,p+"-2",h); d=read(g,T7,S7); d["L"]=d["L"].round(2).tolist(); print(json.dumps(dict(kind=kind,part=part,cause=c,seed=j,strength=m0,**{k:(round(v,2) if isinstance(v,float) else [round(x,2) for x in v] if isinstance(v,list) else v) for k,v in d.items()})),flush=True)
