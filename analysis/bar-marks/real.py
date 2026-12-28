"""The real series, read like the own videos; BELT by video and by frame type; BROTHER sent through the compression of the others.   PY -B analysis/bar-marks/real.py WORK > analysis/bar-marks/real.txt"""
import sys,json; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import *; import make
W=sys.argv[1]; T7,S7,sh=table(np.load(W+"/marks.npz")); Y={n:np.load(f"{W}/{n}.y.npy",mmap_mode="r") for n in("brother","rate","belt")}
def out(t,d): print(json.dumps(dict(kind=t,**{k:(round(v,2) if isinstance(v,float) else [round(float(x),2) for x in v] if isinstance(v,(list,np.ndarray)) else v) for k,v in d.items()})),flush=True)
out("brother",read(Y["brother"],T7,S7)); out("rate",read(Y["rate"],T7,S7)); out("belt",read(Y["belt"],T7,S7)); out("belt, sets 22,001 to 38,500 as the own videos",read(Y["belt"][22000:38500],T7,S7))
print("\nBELT by video: lines, error of the bars, L at 1, far L, L inside a block, across its edge"); V=[]
for v in range(25):
    d=read(Y["belt"][v*5500:(v+1)*5500],T7,S7); V.append([d["bars"],d["L"][0],d["far"],d["inside"],d["across"]]); print(f"  {v:2d} {d['lines']:5d} {d['bars']:.2f} {d['L'][0]:6.1f} {d['far']:5.2f} {d['inside']:6.1f} {d['across']:5.1f}   +- {d['err']:.2f}",flush=True)
V=np.array(V[:24]); print("  spread between the 24 full videos: L at 1",V[:,1].std(ddof=1).round(2),"far",V[:,2].std(ddof=1).round(2),"; correlation of the bars' error with L at 1",np.corrcoef(V[:,0],V[:,1])[0,1].round(2))
print("\nBy type of frame (first frame of the set):"); 
for n,st in(("belt",2),("rate",1)):
    H=np.load(f"{W}/{n}.head.npy")[::st]; y=Y[n]; s=strip(y); i=wide20(s); a,_,_=shapes(cells(s[i]),T7,S7); I=H[i,0]==1
    for t,q in(("I",I),("P",~I)):
        if q.sum()>1000: L=link(a[q],7); print(f"  {n} {t}: {q.sum()} lines, error of the bars {np.median(coarse2(y[i[q]])):.2f}, L 1 to 7",L.round(2).tolist(),"+-",spread(a[q],7).round(2).tolist(),flush=True)
        else: print(f"  {n} {t}: {q.sum()} lines, too few")
print("\nBROTHER's real sets sent through the other compressions:")
for n,cod,h,crf in(("rate","vp8",1,27),("belt","h264",2,25)):
    make.CODEC["g"]=["-c:v","libx264","-crf",str(crf),"-preset","medium","-x264-params","threads=1:lookahead_threads=1"]; y1=squeeze(np.asarray(Y["brother"],np.float32)/64,"g",f"{W}/real-1",h)[0]/64.; g,by=squeeze(y1,cod,f"{W}/real-2",h); out("brother compressed as "+n,read(g,T7,S7))
