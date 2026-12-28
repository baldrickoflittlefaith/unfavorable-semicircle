"""Loads each shape's points in the order they were posted (red, green, blue = three directions). Run from the project folder."""
import numpy as np, glob, os
V="viewer/composites/"; rd=lambda p:np.fromfile(p,np.uint8).reshape(-1,3).astype(float)
W="analysis/point-order/work/"
def ok(P,t=6): return P[(P.max(1)>t)&~np.isnan(P[:,0])]
def locus(k):
    """copy k: two videos, the first two frames of each held colour (piece.py's rule), black left out"""
    out=[]
    for i in (2*k,2*k+1):
        a=rd(V+"series/locus-%d.rgb"%i); a[a.max(1)<60]=np.nan; a=np.concatenate([a,np.full((7,3),np.nan)])[1:1+6*131025].reshape(-1,6,3)
        with np.errstate(all="ignore"): m=np.where(np.isnan(a[:,0]),a[:,1],a[:,0])
        out.append(m)
    return ok(np.concatenate(out),40)
def panel(name,w,x0,x1,y0,y1,cut=None):
    a=rd(V+"one-offs/%s.rgb"%name); a=a[:len(a)//w*w].reshape(-1,w,3).copy()
    if cut: a[cut[2]:cut[3],cut[0]:cut[1]]=0
    return ok(a[y0:y1,x0:x1].reshape(-1,3))
def dual():
    a=np.concatenate([rd(V+"series/dual-%d.rgb"%i) for i in range(10)]); return ok(a[:len(a)//2*2].reshape(-1,2,3).mean(1))
S={"dual":dual,"locus-piece":lambda:np.load("analysis/locus-grid/work/piece.npy"),
 "fend-rest":lambda:np.load("analysis/ramps/work/fend.npy")[29404:],
 "breadth-0":lambda:rd(V+"series/breadth-0.rgb"),"breadth-1":lambda:rd(V+"series/breadth-1.rgb"),
 "diagonal":lambda:rd(V+"one-offs/diagonal.rgb"),"jalvinsach":lambda:rd(V+"one-offs/jalvinsach.rgb"),
 "root":lambda:ok(rd(V+"one-offs/root.rgb"),40),
 "moth-one-reading":lambda:rd(V+"series/moth-0.rgb")[::2][147905:234332],
 "point":lambda:rd(V+"clips/point.rgb"),"stem":lambda:rd(V+"one-offs/stem.rgb"),"lock":lambda:rd(V+"one-offs/lock.rgb")}
for k in range(8): S["locus-copy-%d"%k]=lambda k=k:locus(k)
for k in range(4): S["slim-%d"%k]=lambda k=k:rd(V+"series/slim-%d.rgb"%k)
for n,a in {"golden-top-left":(0,384,0,384),"golden-top-right":(384,769,0,384),"golden-bottom-left":(0,384,384,673),"golden-bottom-right":(384,769,384,673),"golden-band":(0,769,673,769)}.items(): S[n]=lambda a=a:panel("golden",769,*a)
for n,a in {"harvest-top-left":(0,400,1,321,(34,165,36,140)),"harvest-top-right":(401,750,1,321),"harvest-middle":(0,750,325,628),"harvest-bottom-band":(0,750,629,700),"harvest-flag":(36,162,39,137)}.items(): S[n]=lambda a=a:panel("harvest",750,*a)
MAIN=list(S)
def others():
    """every other colour file of 1,000 frames or more"""
    d={}
    for p in sorted(glob.glob(V+"series/*.rgb")+glob.glob(V+"one-offs/*.rgb")+glob.glob(V+"clips/*.rgb")+glob.glob(V+"*.rgb")):
        n=os.path.basename(p)[:-4]
        if n in S or n.startswith(("dual-","locus-","fend-")) or os.path.getsize(p)<3000: continue
        d["file "+p[len(V):-4]]=lambda p=p:rd(p)
    return d
def load(n):
    return ok(S[n]() if n in S else others()[n]())
