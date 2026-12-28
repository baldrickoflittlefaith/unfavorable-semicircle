"C. Every raw video: does a frame repeat at even steps, at which speed, and at which place in the period?  Run from the project folder."
import numpy as np, glob, json, re
C="viewer/composites/"; fps={}
for v in json.load(open("viewer/web/manifest.json"))["videos"]:
    p=f"{C}{v['coll']}/{v['slug']}.rgb"
    try: fps[p]=round(len(np.memmap(p,np.uint8))/3/(v["pictureEnd"]+.04))
    except Exception: pass
key=lambda p:[int(t) if t.isdigit() else t for t in re.split(r"(\d+)",p)]
print("video | frames | saved speed | true speed | supposed repeats that change (over 12 levels) | other steps that change | pixels | phases that fit (0-1)")
for p in sorted(glob.glob(C+"one-offs/*.rgb")+glob.glob(C+"series/*.rgb"),key=key):
    if "locus" in p or "moth" in p and "moth-0" not in p and "moth-1.rgb" not in p: continue
    x=np.fromfile(p,np.uint8).reshape(-1,3).astype(np.int16); n=len(x); f0=fps.get(p,30); d=np.abs(np.diff(x,axis=0)).max(1)>12; k=np.arange(n)
    if d.sum()<20: continue
    got=None
    for f in np.arange(1,f0,.5):
        r=[]
        for ph in np.arange(0,1,1/60):
            rep=np.diff(np.floor(k*f/f0+ph+1e-9).astype(int))==0; r.append((d[rep].mean(),ph,d[~rep].mean()))
        b=min(r)
        if b[0]<.01 and b[0]<b[2]/10: got=(f,b,[round(q[1],2) for q in r if q[0]<.01 and q[0]<=b[0]+.002]); break
    nm=p[len(C):-4]
    if got: f,b,ph=got; print(nm,"|",n,"|",f0,"|",f,"| %.4f | %.3f | %.1f |"%(b[0],b[2],n*f/f0),min(ph),"to",max(ph),"(%d of 60)"%len(ph),flush=True)
    else: print(nm,"|",n,"|",f0,"| no repeats at even steps | - | %.3f | %d |"%(d.mean(),n),flush=True)
