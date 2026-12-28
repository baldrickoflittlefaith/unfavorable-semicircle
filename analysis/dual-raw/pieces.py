# DUAL taken apart again.  usage: python pieces.py old|raw OUTDIR > pieces-MODE.txt      CHECKS.txt, 6 and 8
# "old" feeds the stretched picture and the old numbers through this script, to show that it gives the old answer. Same steps as shape-views/pieces.py.
import sys; MODE,O=sys.argv[1:3]; sys.path[:0]=["analysis/dual-raw","analysis/shape-views"]
from views import *; import rawdual as raw
import csv; matplotlib.use("Agg"); import matplotlib.pyplot as plt
old=MODE=="old"; U=raw.U.astype(int) if not old else np.unique((lambda a:a[a.max(1)>6])(np.array(Image.open(raw.OLD).convert("RGB")).reshape(-1,3)),axis=0).astype(int)
Z_=(lambda v:v) if old else (lambda v:raw.b_(v)); L_=(lambda v:v) if old else (lambda v:v/raw.K[2]); st=2 if old else 1; H=256 if old else 128; off=0 if old else 22; M=256+2*off; top=255+off      # across and up: old scale, with room for what was cut off; depth: raw
cx=U[:,0]+off if old else (U[:,0]*raw.K[0]+raw.C[0]).round().astype(int)+off; cy=top-(U[:,1] if old else (U[:,1]*raw.K[1]+raw.C[1]).round().astype(int)); sam=(1/raw.K[1],1/raw.K[0],1) if not old else (2,2,2)
red=lambda c:(c-off) if old else raw.r_(np.asarray(c)-off); green=lambda w:(top-w) if old else raw.g_(top-np.asarray(w))
def near_map(z):
    n=np.full((M+48,M+48),-1.); np.maximum.at(n,(cy+24,cx+24),256.-z); n=nd.grey_erosion(nd.grey_dilation(n,footprint=disc(3)),footprint=disc(3))[24:-24,24:-24]; m=nd.median_filter(n,5); h=np.where((n>=0)&(m>=0),m,n); return np.where(n>=0,256-h,np.nan)
Fm,Bm=(nearest(U*(256/255.),(R,G,B),3),255-nearest(U*(256/255.),(-R,G,-B),3)[:,::-1]) if old else (near_map(U[:,2]),256-near_map(256-U[:,2])); ok=~np.isnan(Fm)&~np.isnan(Bm); at=lambda r,g:(top-g,r+off)
def cut(z,t=4,r=4):
    m=np.zeros((M+20,M+20),bool); q=np.abs(U[:,2]-Z_(z))<=(t if old else round(L_(t)+.01)); m[cy[q]+10,cx[q]+10]=1; e=nd.binary_closing(m,disc(r))
    for a in () if not old else (e[10,:],e[265,:],e[:,10],e[:,265]):
        i=np.nonzero(a)[0]
        if len(i)>1:
            for s in np.split(i,np.nonzero(np.diff(i)>45)[0]+1): a[s[0]:s[-1]+1]=1
    return nd.binary_opening(nd.binary_fill_holes(e),disc(2))[10:M+10,10:M+10]
def part(m,p):
    L=nd.label(m)[0]
    if not L[p]:      # the seed fell just beside its piece after rounding: nearest place within 4
        y,x=np.nonzero(m); d=np.hypot(y-p[0],x-p[1]); print("   (seed at row %d column %d moved %.1f)"%(*p,d.min())); assert d.min()<=4; p=(y[d.argmin()],x[d.argmin()])
    return L==L[p]
hh=np.where(ok,Fm,-50); flat=ok&(nd.maximum_filter(hh,3)-nd.minimum_filter(hh,3)<(7 if old else 3))
seed={"mouth":[(119,77)],"left eye and tail":[(97,166)],"nose":[(143,130)],"right eye":[(178,172)],"fold under the nose":[(130,94)],"face":[(133,180),(196,124)],"chin strip":[(115,33)],"lower-left piece":[(42,30)],"pointed tip, lower left":[(19,10)],
 "ragged edge, right":[(189,39)],"ragged edge, middle":[(148,24)],"brim":[(108,204)],"right ear tab":[(246,153)],"right cheek tab":[(218,100)],"top spike":[(110,250)],"second top spike":[(183,222)],"upper-left spike":[(45,209)],"left spike":[(22,158)],"right spike":[(246,235)]}
if not old: del seed["left spike"]      # in the raw colours it is one flat sheet with the upper-left spike
fr=("mouth","left eye and tail","nose","right eye","fold under the nose"); near1=Fm<Z_(35); L1=np.zeros((M,M),np.int32)
for i,n in enumerate(fr,1):
    for p in seed[n]: a=at(*p); L1[a[0]-2:a[0]+3,a[1]-2:a[1]+3]=i
L1[~near1]=-1; h1=nd.gaussian_filter(np.where(near1,Fm,Z_(60)),1.2); L1=nd.watershed_ift((h1*(4 if old else 4*raw.K[2])).clip(0,255).astype(np.uint8),L1.astype(np.int16)); L1[~near1]=0
V={n:L1==i for i,n in enumerate(fr,1)}; used=near1.copy(); core={}
for n,ps in seed.items():
    if n in V: continue
    m=np.zeros_like(ok)
    for p in ps: near=True if old or n not in ("chin strip","lower-left piece") else np.abs(np.where(ok,Fm,999)-np.median(Fm[at(*p)[0]-2:at(*p)[0]+3,at(*p)[1]-2:at(*p)[1]+3]))<=4; m|=part(flat&~near1&near,at(*p))
    x=np.arange(M)[None,:].repeat(M,0)-off
    if n=="top spike": m&=x<166
    if n=="second top spike": m&=x>=166
    core[n]=m
D=np.stack([nd.distance_transform_edt(~m) for m in core.values()]); med=np.array([np.median(Fm[m]) for m in core.values()]); own=D.argmin(0)
for i,n in enumerate(core): V[n]=(own==i)&ok&~used&(D.min(0)<=5)&(np.abs(np.where(ok,Fm,999)-med[i])<L_(22))
rest=ok&~np.any(list(V.values()),0); print("places covered from the front: %d; in a named piece %.2f; left over %.2f"%(ok.sum(),1-rest.sum()/ok.sum(),rest.sum()/ok.sum()))
# --- the nose, and the hollows behind the eyes
row=np.arange(M)[:,None]; band=(row>top-155)&(row<top-83); back_nose=part(nd.binary_opening((Bm>Z_(165))&ok&band,disc(3)),at(143,125)); hole_r=part((Bm<Z_(112))&ok,at(181,167)); hole_l=part((Bm<Z_(118))&ok,at(101,163))
iou=lambda a,b:(a&b).sum()/(a|b).sum(); face_whole=nd.binary_fill_holes(part(cut(66,6)|cut(45)|V["face"],at(133,180)))
print("the same outline at the front and at the back (1 = identical): nose %.2f, right eye %.2f, left eye %.2f; left eye's hollow lying inside its front outline %.2f"%(iou(V["nose"],back_nose),iou(V["right eye"],hole_r),iou(V["left eye and tail"],hole_l),(hole_l&V["left eye and tail"]).sum()/max(hole_l.sum(),1)))
for n,m in (("back lump behind the nose",back_nose),("hollow behind the right eye",hole_r),("hollow behind the left eye",hole_l)):
    e=nd.binary_erosion(m,disc(2)); g=nd.binary_dilation(m,disc(9))&~nd.binary_dilation(m,disc(4))&ok; print("  %s: back at %.0f, just outside it %.0f, area %d, red %d-%d, green %d-%d"%(n,np.median(Bm[e]),np.median(Bm[g]),m.sum(),*red(np.r_[np.nonzero(m)[1].min(),np.nonzero(m)[1].max()]),*green(np.r_[np.nonzero(m)[0].max(),np.nonzero(m)[0].min()])))
c=nd.binary_erosion(V["nose"]&back_nose,disc(4)); i=c[cy,cx]; f,b=np.median(Fm[c]),np.median(Bm[c]); z=U[i,2]; print("  inside the outline the nose and the back lump share (edge left off, %d places): %d different points, %.1f%% of them more than %d levels from both the front (%.0f) and the back (%.0f)"%(c.sum(),len(z),100*((z>Fm[cy[i],cx[i]]+L_(12))&(z<Bm[cy[i],cx[i]]-L_(12))).mean(),L_(12),f,b))
print("\npiece | places | front (10-90%) | back, middle value (10-90%) | thickness | back just outside it | its own back?"); rows=[]
for n,m in V.items():
    e=nd.binary_erosion(m,disc(2)); e=e if e.sum()>30 else m; b=e&({"nose":back_nose,"right eye":hole_r,"left eye and tail":hole_l}.get(n,e)); ring=nd.binary_dilation(m,disc(9))&~nd.binary_dilation(m,disc(4))&ok
    f=np.percentile(Fm[e],[10,50,90]); k=np.percentile(Bm[b],[10,50,90]); o=np.median(Bm[ring]); out=(nd.binary_dilation(m,disc(4))&~m&~ok).sum()/max((nd.binary_dilation(m,disc(4))&~m).sum(),1)
    mine="hidden" if n=="fold under the nose" else "yes" if abs(k[1]-o)>L_(15) or out>.4 else "hidden"; slope="sloping" if k[2]-k[0]>L_(25) else "flat"
    y,x=np.nonzero(m); rows.append([n,int(m.sum()),*f.round().astype(int),*k.round().astype(int),int(round(k[1]-f[1])),int(o),mine,slope,*[int(round(float(q))) for q in (red(x.min()),red(x.max()),green(y.max()),green(y.min()))]]); r=rows[-1]
    print("%-24s | %5d | %3d (%d-%d) | %3d (%d-%d) | %3d | %3d | %s, %s | red %d-%d, green %d-%d"%(n,r[1],r[3],r[2],r[4],r[6],r[5],r[7],r[8],r[9],mine,slope,*r[12:]))
print("pieces with a back of their own: %d of %d; of those, sloping %d"%(sum(r[10]=="yes" for r in rows),len(rows),sum(r[10]=="yes" and r[11]=="sloping" for r in rows)))
# --- the two explanations, scored alike
zz=np.arange(H//st)*st+st/2; tol=(6,) if old else (3,4,6); fv,bv=Fm[::st,::st],Bm[::st,::st]
def score(f,b,extra=None):
    okk=~np.isnan(f); s=(zz>=np.where(okk,f,999)[...,None])&(zz<=np.maximum(np.where(okk,b,-1),np.where(okk,f+st,-1))[...,None])
    if extra is not None: s|=extra
    p=np.pad(s,1); sk=p&~nd.binary_erosion(p); d=nd.distance_transform_edt(~sk,sampling=sam); d=d[cy//st+1,cx//st+1,U[:,2]//st+1]; return [float((d<=t).mean()) for t in tol]
fn=np.where(ok[::st,::st],fv,np.nan); bn=np.where(ok[::st,::st],bv,np.nan); print("\nshare of DUAL's points within",tol,"levels of the model's surface")
def best(l,S): print("  %-66s"%l," ".join("%.2f (at %.0f)"%max((s[j],c) for s,c in S) for j in range(len(tol)))); return [max(s[j] for s,_ in S) for j in range(len(tol))]
a=best("one picture into height, DUAL's own front, flat back",[(score(fn,np.where(np.isnan(fn),np.nan,Z_(c))),Z_(c)) for c in range(60,256,8)]); m=best("one picture into height, DUAL's own front, mirrored back",[(score(fn,2*Z_(c)-fn),Z_(c)) for c in range(40,220,6)])
s1=np.zeros(fn.shape+(H//st,),bool)
for r in rows: s1|=V[r[0]][::st,::st][...,None]&(zz>=r[3])&(zz<=r[6])
s=best("separate flat pieces, each with one front and one back (%d)"%len(rows),[(score(np.full_like(fn,np.nan),np.zeros_like(fn),s1),0)]); best("for comparison, DUAL's own front and own back",[(score(fn,bn),0)])
for j,t in enumerate(tol): d=s[j]-max(a[j],m[j]); print("  tolerance %d: separate pieces ahead by %.2f -> %s"%(t,d,"separate shapes" if d>=.1 else "one picture" if d<=-.1 else "can't tell"))
sd=lambda v:"%.0f"%((np.percentile(v,90)-np.percentile(v,10))/2.56); print("  spread of the back: %s; of front + back, halved: %s; of the thickness: %s.  Needed: under %d"%(sd(Bm[ok]),sd((Bm+Fm)[ok]/2),sd((Bm-Fm)[ok]),10 if old else 4))
w=5 if old else 2
for l,Y in (("front",Fm),("back",Bm)): y=np.where(ok,Y,-50); v=Y[ok&(nd.maximum_filter(y,3)-nd.minimum_filter(y,3)<(7 if old else 3))]; h=np.histogram(v,np.arange(0,261,w))[0]; print("  %s sheets by depth, steps of %d (share of flat places %.2f):"%(l,w,len(v)/ok.sum()),{int(i*w):int(c) for i,c in enumerate(h) if c>300})
if old: sys.exit()
csv.writer(open(O+"/dual-pieces-raw.tsv","w"),delimiter="\t").writerows([["piece","places","front10","front","front90","back10","back","back90","thickness","back_outside","own_back","back_shape","red_from","red_to","green_from","green_to"]]+rows)
# --- pictures
def rim(m):
    f=plt.figure(); c=plt.contour(np.pad(nd.gaussian_filter(np.pad(m,3).astype(float),1.3),0),[.5]).allsegs[0]; plt.close(f); return [s-3 for s in c if len(s)>12]
TONE={"spikes":"#8fa3b8","brim":"#c9b458","face":"#ecd9c0","front":"#d9574a"}
def layer(n): f=[r[3] for r in rows if r[0]==n][0]; return "front" if f<Z_(35) else "face" if f<Z_(95) else "brim" if f<Z_(160) else "spikes"
lim=lambda a:(a.set_aspect("equal"),a.set_xlim(2,246),a.set_ylim(10,254),a.axis("off"))
fig,ax=plt.subplots(4,5,figsize=(17,16.5))
for a,r in zip(ax.flat,rows):
    m=face_whole if r[0]=="face" else V[r[0]]; a.contourf(red(np.arange(M)),green(np.arange(M)),nd.gaussian_filter(ok*1.,1),[.5,2],colors=["#e9e9e6"])
    for s in rim(m): a.fill(red(s[:,0]),green(s[:,1]),color=TONE[layer(r[0])],ec="#222",lw=1.3)
    a.set_title("%s\nfront %d, back %s\nthickness %s"%(r[0],r[3],("%d%s"%(r[6]," (sloping)" if r[11]=="sloping" else "")) if r[10]=="yes" else "hidden (%d here)"%r[6],r[8] if r[10]=="yes" else "at most %d"%r[8]),fontsize=11)
for a in ax.flat: lim(a)
plt.tight_layout(); plt.savefig(O+"/dual-pieces-raw.png",dpi=75); plt.close()
order=sorted(rows,key=lambda r:-r[3]); fig,a=plt.subplots(figsize=(11,11.4))
def fill(m,c,z,dash=False,lw=1.8):
    for s in rim(m):
        if dash: q=far[s[:,1].round().astype(int).clip(0,M-1),s[:,0].round().astype(int).clip(0,M-1)]<4; s=np.where(q[:,None],np.nan,s); a.plot(red(s[:,0]),green(s[:,1]),color="#333",lw=1.1,ls=(0,(4,3)),zorder=50)
        else: a.fill(red(s[:,0]),green(s[:,1]),fc=c,ec="#1b1b1b",lw=lw,zorder=z,joinstyle="round")
fill(rest&(Fm>Z_(150)),"#6d8096",1); c0=cut(182,6); L0,k0=nd.label(c0); c0=np.isin(L0,[i for i in range(1,k0+1) if top-np.nonzero(L0==i)[0].mean()>135]); hid=[c0,cut(121,6)]
edge=np.zeros_like(ok)
for m in V.values(): edge|=m^nd.binary_erosion(m)
far=nd.distance_transform_edt(~(edge|~ok)); fill(hid[0],TONE["spikes"],2); fill(hid[1],TONE["brim"],3)
for r in order:
    if layer(r[0])!="front": fill(V[r[0]] if r[0]!="face" else face_whole,TONE[layer(r[0])],4 if layer(r[0])!="face" else 5)
for r in order:
    if layer(r[0])=="front": fill(V[r[0]],{"mouth":"#b8322a"}.get(r[0],TONE["front"]) if r[0]!="fold under the nose" else "#e58a7a",6)
fill(hid[0],None,0,True); fill(hid[1],None,0,True); lim(a); g=lambda t:[r[3] for r in rows if layer(r[0])==t]
a.set_title("DUAL's front as flat cut-outs. Solid lines: edges you can see. Dashed: edges hidden behind a nearer piece.\nThe colors only mark the depth, in raw blue levels: red %d-%d, skin %d-%d, yellow %d-%d, blue %d and beyond."%(min(g("front")),max(g("front")),min(g("face")),max(g("face")),min(g("brim")),max(g("brim")),min(g("spikes"))),fontsize=11); plt.tight_layout(); plt.savefig(O+"/dual-drawing-raw.png",dpi=95)
