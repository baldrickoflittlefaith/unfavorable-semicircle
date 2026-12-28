"""Every unit of CHECKS.txt: (video, unit, colours n x 3, missing places, columns if a picture).  Run from the project folder."""
import csv, glob, os, re, subprocess, numpy as np
C="viewer/composites/"; O=C+"one-offs/"; S=C+"series/"
r=lambda *n: np.concatenate([np.fromfile(i,np.uint8).reshape(-1,3) for i in n])
def first(a,f,fps=30):
    "videos saved faster than they were made: average the frames of each value, at the phase where the fewest repeats change"
    d=np.abs(np.diff(a.astype(int),axis=0)).max(1)>6; best=None
    for ph in np.arange(0,1,1/60):
        s=np.floor(np.arange(len(a))*f/fps+ph+1e-9).astype(int); w=d[np.diff(s)==0].mean()
        if best is None or w<best[0]: best=(w,s-s[0])
    s=best[1]; c=np.bincount(s); return np.rint(np.stack([np.bincount(s,a[:,k])/c for k in range(3)],1)).astype(np.uint8)
def place(a,f,ph,n):
    "videos saved slower: frame t shows value floor(t*f/30+ph); the others are missing"
    g=np.zeros((n,3),np.uint8); m=np.ones(n,bool); p=np.floor(np.arange(len(a))*f/30+ph).astype(int); ok=(p<n)&(p>=0); g[p[ok]]=a[ok]; m[p[ok]]=0; return g,m
def clip_rgb(q):
    y,u,v=np.asarray(q,float).T; y=(y-16)*255/219; u=(u-128)*255/224; v=(v-128)*255/224
    return np.clip(np.rint(np.stack([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],1)),0,255).astype(np.uint8)
def frames(p):
    "middle colour of the picture area of every frame, as in analysis/twitter-pages/later.py"
    w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(",").split(",")[:2]); out=[]
    q=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","fatal","-threads","1","-i",p,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
    while len(b:=q.stdout.read(w*h*3))==w*h*3:
        f=np.frombuffer(b,np.uint8).reshape(h,w,3); m=0 if w==50 else (w-50)//2; out.append(np.median(f[m:h-m,m:w-m].reshape(-1,3),0))
    return np.rint(np.array(out)).astype(np.uint8)
RATE={**{O+k:25 for k in "port run node cfo gen coef revi azo-0 azo-1 azo-2 azo-3 azo-4 diff cullet stem crimp".split()},O+"retio":28}
WIDTH=dict(port=332,run=449,node=699,cfo=365,gen=240,coef=83,revi=32,golden=769,loyal=256,jalvinsach=500,rapid=500,redloc=90)
def units():
    speed={}
    for l in open("analysis/frame-speed/speeds.tsv").read().split("\n")[1:]:
        t=l.split("\t")
        if len(t)>4 and "moth" in t[0] and float(t[4])!=30: speed[C+t[0]]=float(t[4])
    for p in sorted(glob.glob(C+"**/*.rgb",recursive=True)):
        k=p[:-4]; v=k[len(C):]; a=r(p); nm=os.path.basename(k)
        if len(a)<32: continue
        yield v,"as saved",a,None,WIDTH.get(nm) if k not in RATE else None
        if k in RATE: b=first(a,RATE[k]); yield v,"%d a second"%RATE[k],b,None,WIDTH.get(nm)
        if k in speed: yield v,"%g a second"%speed[k],first(a,speed[k]),None,None
        if nm=="n-brill": yield v,"21 of 25 a second",first(a,21,25),None,None
        if "series/fend" in k: yield v,"10 a second",first(a,10),None,None
        if "series/locus" in k or nm=="root":
            for f in (15,5): yield v,"%d a second"%f,first(a,f),None,None
        if "series/dual" in k: yield v,"5 a second",first(a,5),None,None
    for k in ("lock","relock"): g,m=place(r(O+k+".rgb"),38,.35,62500); yield "one-offs/"+k,"250 wide, lost pixels empty",g,m,250
    g,m=place(r(O+"brill-49999-long.rgb"),38,.35,50000); yield "one-offs/brill-49999-long","1000 wide, lost pixels empty",g,m,1000
    q=[place(r(C+f"brine/{i}.rgb"),55.5,-2.8,10000) for i in range(16)]; yield "brine, joined","1000 wide, lost pixels empty",np.concatenate([x[0] for x in q]),np.concatenate([x[1] for x in q]),1000
    q=[place(r(S+f"clean-{i}.rgb"),31,.35,32771) for i in range(8)]; yield "clean, joined","512 wide, lost pixels empty",np.concatenate([x[0] for x in q])[:262144],np.concatenate([x[1] for x in q])[:262144],512
    yield "brother, joined","23 a second",np.concatenate([first(r(S+f"brother-{i}.rgb"),23) for i in ["0","1","2"]+list(range(3,32))])[:262144],None,512
    yield "dual, joined","15 a second",r(*[S+f"dual-{i}.rgb" for i in range(10)])[1::2],None,769
    yield "broad, joined","as saved",r(*[S+f"broad-{i}.rgb" for i in range(10)]),None,1000
    yield "form, joined","as saved",r(*[O+f"form-{i}.rgb" for i in range(3)]),None,1664
    yield "fend, joined","as saved",r(*[S+f"fend-{i}.rgb" for i in range(20)]),None,297
    # woven parts
    F=np.concatenate([first(r(S+f"fond-{i}.rgb"),4)[:5700] for i in range(8)]).reshape(228,200,3); yield "fond, joined","4 a second",F.reshape(-1,3),None,200
    q=F[30:220].astype(float); q=q-q.mean(0); band=np.median(q,1); s=np.array([np.corrcoef(q[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); A=s>.5
    yield "fond, joined","bands alone",F[:,A].reshape(-1,3),None,int(A.sum()); yield "fond, joined","lines alone",F[:,~A].reshape(-1,3),None,int((~A).sum())
    J=r(O+"jalvinsach.rgb").reshape(500,500,3)
    for i in (0,1): yield "one-offs/jalvinsach",("even","odd")[i]+" rows alone",J[i::2].reshape(-1,3),None,500
    G=r(O+"golden.rgb").reshape(769,769,3); H=r(O+"harvest.rgb").reshape(700,750,3)[:,np.arange(750)%15!=8]; yield "one-offs/harvest","14 a second",H.reshape(-1,3),None,700
    box={"golden":[("top left",0,376,0,384),("top right",0,376,386,769),("bottom left",386,674,0,384),("bottom right",386,674,386,769),("strip",676,769,0,769),("whole",0,769,0,769)],
         "harvest":[("top left",138,320,0,372),("flag",2,138,0,372),("top right",2,288,376,700),("bottom",330,700,0,700),("whole",0,700,0,700)]}
    for n,P in (("golden",G),("harvest",H)):
        yy,xx=np.mgrid[:P.shape[0],:P.shape[1]]; g=(yy%2==1)&(xx%2==1)
        for t,y0,y1,x0,x1 in box[n]:
            b=P[y0:y1,x0:x1]; m=g[y0:y1,x0:x1]; ys,xs=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0))
            if t!="whole": yield "one-offs/"+n,t+", all",b.reshape(-1,3),None,x1-x0
            yield "one-offs/"+n,t+", grid alone",b[np.ix_(ys,xs)].reshape(-1,3),None,len(xs); yield "one-offs/"+n,t+", rest alone",b[~m],None,None
    # Twitter
    T="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; Y="sources/web-finds/youtube-reuploads/"
    f=[first(frames(T+f"FMI series/♐FMI {i}.mp4"),25) for i in range(16)]
    for i,a in enumerate(f): yield "twitter/fmi","FMI %d, 25 a second"%i,a,None,78
    yield "twitter/fmi","joined, 15 before 14",np.concatenate([f[i] for i in list(range(14))+[15,14]]),None,78
    for i,k in enumerate(("Zi-uLgHqHm0","_rWvYAIGyHo")):
        p=[x for x in glob.glob(Y+k+".*") if not x.endswith((".json",".webp"))]; yield "twitter/strand","STRAND %d, 25 a second"%i,first(frames(p[0]),25),None,599
    W=dict(EL=70,RIA=25,LEE=128,CAB=32,MUL=64,NIL=1000)
    for k,w in W.items():
        z=np.load(f"analysis/blends/data/clips-{k}.npz"); n=np.array([int(re.match(rf"♐{k} (\d+)",s)[1]) for s in z["stem"]]); o=np.argsort(n,kind="stable"); c=clip_rgb(z["whole"]); yield "twitter/"+k.lower(),"number order, closed up",c[o],None,None
        a=np.zeros((n.max()+1,3),np.uint8); m=np.ones(len(a),bool); a[n]=c; m[n]=0; yield "twitter/"+k.lower(),"number order, gaps kept",a,m,w
    z=np.load("analysis/blends/data/clips-POINT.npz"); yield "twitter/point","by time stamp",clip_rgb(z["whole"])[np.argsort(z["stem"])],None,None
    z=np.load("analysis/blends/data/clips-April.npz"); c=clip_rgb(z["whole"]); n=np.array([int(s[1:]) for s in z["stem"]]); yield "twitter/april-10","number order",c[np.argsort(n)],None,None
    rows=re.findall(r"\| Twitter\s+\| (\S+ \S+)\s+\| \S*?(\d+)\s+\| \d+",open("sources/community-wiki/docs/April_10_twitter_series.md",encoding="utf-8").read().replace("04:3 0:44","04:30:44")); D={int(x):i for i,x in enumerate(n)}; seen=[]
    for t,x in sorted(rows):
        if int(x) in D and int(x) not in seen: seen.append(int(x))
    yield "twitter/april-10","posting order, %d clips"%len(seen),c[[D[x] for x in seen]],None,None
    # complete copies of pictures that lost pixels in the video, or of which few clips are held (added after the main run)
    from PIL import Image
    D="sources/community-wiki/docs/"; png=lambda n:np.asarray(Image.open(D+n).convert("RGB"))
    a=png("june_22_LOCK_version.png"); yield "picture/lock-2022","250 wide",a.reshape(-1,3),None,250
    a=png("june_22_brill_composite.jpg"); yield "picture/brill-2022","1000 wide, JPEG",a.reshape(-1,3),None,1000
    a=png("june_22_GOLDEN_version.png"); yield "picture/golden-2022","769 wide",a.reshape(-1,3),None,769
    a=png("Strand_599.full.png"); w=a.shape[1]; a=a.reshape(-1,3); yield "picture/strand","as posted",a,None,None; yield "picture/strand","25 a second",first(a,25),None,599
def with_columns():
    for v,u,a,m,w in units():
        yield v,u,a,m
        if w and len(a)//w>=8:
            h=len(a)//w; i=np.arange(h*w).reshape(h,w).T.ravel(); yield v,u+", down the columns",a[i],None if m is None else m[i]
if __name__=="__main__":
    n=0;t=0
    for v,u,a,m in with_columns(): n+=1;t+=len(a);print(v,"|",u,"|",len(a),"|",0 if m is None else int(m.sum()))
    print(n,"units,",t,"values")
