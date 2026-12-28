"""Independent marks at other strengths of the first step (later addition).   PY -B analysis/bar-marks/matched.py WORK > analysis/bar-marks/matched.txt"""
import sys,json; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import *; import make
W=sys.argv[1]; T7,S7,sh=table(np.load(W+"/marks.npz"))
for kind,cod,h,m,at,steps in(("rate","vp8",1,16384,0,(23,24,25,26)),("belt","h264",2,16500,22000,(21,22,23,24))):
    b,l=places(np.asarray(np.load(f"{W}/{kind}.y.npy",mmap_mode="r")[at:at+m],np.float32)/64)
    for crf in steps:
        for j in(0,1):
            r=np.random.default_rng(7000+100*crf+j); o,_=order("D",m,r,None,None); make.CODEC["g"]=["-c:v","libx264","-crf",str(crf),"-preset","medium","-x264-params","threads=1:lookahead_threads=1"]
            y1=squeeze(draw(b,l,o,T7,S7,sh,26.),"g",f"{W}/match-1",h)[0]/64.; g,by=squeeze(y1,cod,f"{W}/match-2",h); d=read(g,T7,S7); print(json.dumps(dict(kind=kind,crf=crf,seed=j,**{k:(round(v,2) if isinstance(v,float) else [round(float(x),2) for x in v] if isinstance(v,(list,np.ndarray)) else v) for k,v in d.items()})),flush=True)
