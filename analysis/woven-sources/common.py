"Shared: the parts, the sources, the eight turns."
import numpy as np, os
from PIL import Image
D="sources/community-wiki/docs/"; T=90
def closeup(v,m,sy,sx):
    ys=np.flatnonzero(m.any(1)); xs=np.flatnonzero(m.any(0)); return v[np.ix_(ys,xs)][::sy,::sx],m[np.ix_(ys,xs)][::sy,::sx]
def parts(Z,closed=False):
    pic=lambda k:Z[k].astype(int); G=pic("GOLDEN-2022"); H=pic("HARVEST")[:,np.arange(750)%15!=8]; J=pic("JALVINSACH"); F=pic("FOND"); P={}
    for k,(a,y0,y1,x0,x1) in {"GOLDEN top left":(G,0,376,0,384),"GOLDEN top right":(G,0,376,386,769),"GOLDEN bottom left":(G,386,674,0,384),"GOLDEN bottom right":(G,386,674,386,769),"GOLDEN strip":(G,676,769,0,769),"HARVEST top left":(H,138,320,0,372),"HARVEST flag":(H,2,138,0,372)}.items():
        y,x=np.mgrid[y0:y1,x0:x1]; o=(y%2==1)&(x%2==1); v=a[y0:y1,x0:x1]
        P[k+", second"]=(v,o,y0,x0,k.split()[0]); P[k+", first"]=(v,((y%2==0)&(x%2==0)) if closed else ~o,y0,x0,k.split()[0])
    y=np.broadcast_to(np.arange(4,500)[:,None],(496,500)); P["JALVINSACH even rows"]=(J[4:],y%2==0,4,0,"JALVINSACH"); P["JALVINSACH odd rows"]=(J[4:],y%2==1,4,0,"JALVINSACH")
    r=F[30:220]-F[30:220].mean(0); band=np.median(r,1); s=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); c=np.broadcast_to(s>.5,(228,200))
    P["FOND bands"]=(F,c,0,0,"FOND"); P["FOND lines"]=(F,~c,0,0,"FOND")
    if closed:
        Q={}
        for k,(v,m,y0,x0,w) in P.items(): v,m=closeup(v,m,2 if w=="FOND" else 1,2 if w=="JALVINSACH" else 1); Q[k]=(v,m,y0,x0,w)
        P=Q
    return P
def targets(v,w):
    if w=="FOND": q=v/np.maximum(v.max(2,keepdims=True),1); return {"red share":q[...,0],"green share":q[...,1],"blue share":q[...,2]}
    mx=v.max(2); return {"lit":mx>24,"red":v[...,0]>64,"green":v[...,1]>64,"blue":v[...,2]>64,"bright":mx>160}
def centre(t,m,s=T):
    "chessboard squares, row and column averages off inside each, over the places of the part. Returns A, B and the squares' corners"
    h,w=t.shape; ny,nx=h//s,w//s; oy,ox=(h-ny*s)//2,(w-nx*s)//2; out=[np.zeros((h,w),np.float32) for _ in (0,1)]; at=[[],[]]
    for i in range(ny):
        for j in range(nx):
            c=np.s_[oy+i*s:oy+i*s+s,ox+j*s:ox+j*s+s]; q=t[c].astype(float); o=m[c].astype(float); q=q*o; a=np.maximum(o.sum(1,keepdims=True),1); b=np.maximum(o.sum(0,keepdims=True),1)
            for _ in range(12): q-=q.sum(1,keepdims=True)/a*o; q-=q.sum(0,keepdims=True)/b*o
            k=(i+j)%2; out[k][c]=q; at[k].append((oy+i*s,ox+j*s))
    return out,at
turn=lambda a,u: np.rot90(a[:,::-1] if u>3 else a,u%4)
TN=["as it is","turned 90","turned 180","turned 270","flipped left-right","flipped, turned 90","flipped top-bottom","flipped, turned 270"]
COMM=dict(NIL="NIL_composite_combined.png",NUMBERED="Numbered_2016-07-12_composite.full.png",ORIGINALS="og_series_100.full.png",NEO="Neosquare.full.png",AZO="AZO_0_composite_RGB_600x327_1x1.full.png",ROOT="ROOT-alpha.full.png",STRAND="Strand_599.full.png",FMI="FMI_93s.full.png",REVI="REVI.full.png",DDR="Ddr_done.full.png",LEE="Lee_combined.png",EL="El_partial_composite.png",MUL="MUL_composite.png",COEF="COEF_unadjusted_composite.full.png",DIFF="DIFF_36.full.png",LOYAL="Loyal_composite.full.png",BERING="Bering_original_picture.png",CAB="cab.n25.full.png",BRILL16="BRILL_composite.full.png")
LATER=("PORT","RUN","CFO","GEN","FORM","NODE")
def sources(Z):
    S={}
    for k in Z:
        if k.startswith(("~LOCUS","~BREADTH")) or k in ("GOLDEN","LOCK-video","BRILL-49999"): continue
        S[k]=Z[k]
    k=np.arange(750)%15!=8; S["HARVEST"]=Z["HARVEST"][:,k]; d=Z["DEPTH"]; S["DEPTH"]=d[:,(d[...,0]>=0).any(0)]; S["GOLDEN"]=S.pop("GOLDEN-2022")
    r=np.fromfile("viewer/composites/one-offs/redloc.rgb",np.uint8); S["REDLOC"]=r[:90*90*3].reshape(90,90,3).astype(np.int16)
    for k,n in COMM.items(): S["community "+k]=np.asarray(Image.open(D+n).convert("RGB")).astype(np.int16)
    rng=np.random.default_rng(3)
    for k in ("DUAL","STEM","BROAD","BRILL"):
        a=Z[k]; n=a.shape[0]//128; b=a[:n*128,:n*128].reshape(n,128,n,128,3).swapaxes(1,2).reshape(-1,128,128,3)[rng.permutation(n*n)]; S["shuffled "+k]=b.reshape(n,n,128,128,3).swapaxes(1,2).reshape(n*128,n*128,3)
    return S
