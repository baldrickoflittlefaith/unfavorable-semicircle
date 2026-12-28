# DUAL taken apart.  usage: python pieces.py OUTDIR > pieces.txt     marks in CHECKS.txt
# Front = blue 0. Depth, thickness and places are in levels of 256. Outlines come from the points; the names and the list of seeds are by eye.
import sys; sys.path.insert(0,"analysis/shape-views")
from views import *
import csv; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
O=sys.argv[1]; U=distinct(S["dual"]()).astype(int); _,Q,_=load("dual")
Fm=nearest(Q,(R,G,B),3); Bm=255-nearest(Q,(-R,G,-B),3)[:,::-1]; ok=~np.isnan(Fm)&~np.isnan(Bm); at=lambda r,g:(255-g,r)
def cut(z,t=4,r=4):
    """filled outline of the solid at one depth"""
    m=np.zeros((276,276),bool); q=U[np.abs(U[:,2]-z)<=t]; m[265-q[:,1],q[:,0]+10]=1; c=nd.binary_closing(m,disc(r)); e=c.copy()
    for a in (e[10,:],e[265,:],e[:,10],e[:,265]):      # the object is cut off at 0 and 255: close those edges
        i=np.nonzero(a)[0]
        if len(i)>1:
            for s in np.split(i,np.nonzero(np.diff(i)>45)[0]+1): a[s[0]:s[-1]+1]=1
    return nd.binary_opening(nd.binary_fill_holes(e),disc(2))[10:266,10:266]
part=lambda m,p:(lambda L:L==L[p] if L[p] else L<0)(nd.label(m)[0])
hh=np.where(ok,Fm,-50); flat=ok&(nd.maximum_filter(hh,3)-nd.minimum_filter(hh,3)<7)
# --- the front sheets: seeds by eye, spread over the flat places, walls given to the nearest sheet of like depth
seed={"mouth":[(119,77)],"left eye and tail":[(97,166)],"nose":[(143,130)],"right eye":[(178,172)],"fold under the nose":[(130,94)],"face":[(133,180),(196,124)],"chin strip":[(115,33)],"lower-left piece":[(42,30)],"pointed tip, lower left":[(19,10)],
 "ragged edge, right":[(189,39)],"ragged edge, middle":[(148,24)],"brim":[(108,204)],"right ear tab":[(246,153)],"right cheek tab":[(218,100)],"top spike":[(110,250)],"second top spike":[(183,222)],"upper-left spike":[(45,209)],"left spike":[(22,158)],"right spike":[(246,235)]}
near1=Fm<35; L1=np.zeros((256,256),np.int32); 
for i,n in enumerate(("mouth","left eye and tail","nose","right eye","fold under the nose"),1):
    for p in seed[n]: L1[at(*p)[0]-2:at(*p)[0]+3,at(*p)[1]-2:at(*p)[1]+3]=i
L1[~near1]=-1; h1=nd.gaussian_filter(np.where(near1,Fm,60),1.2); L1=nd.watershed_ift((h1*4).clip(0,255).astype(np.uint8),L1.astype(np.int16)); L1[~near1]=0
V={n:L1==i for i,n in enumerate(("mouth","left eye and tail","nose","right eye","fold under the nose"),1)}
used=near1.copy(); core={}
for n,ps in seed.items():
    if n in V: continue
    m=np.zeros_like(ok)
    for p in ps: m|=part(flat&~near1,at(*p))
    x=np.arange(256)[None,:].repeat(256,0)
    if n=="top spike": m&=x<166
    if n=="second top spike": m&=x>=166
    core[n]=m
D=np.stack([nd.distance_transform_edt(~m) for m in core.values()]); med=np.array([np.median(Fm[m]) for m in core.values()]); own=D.argmin(0)
for i,n in enumerate(core): V[n]=(own==i)&ok&~used&(D.min(0)<=5)&(np.abs(np.where(ok,Fm,999)-med[i])<22)
rest=ok&~np.any(list(V.values()),0); print("places covered from the front: %d; in a named piece %.2f; left over (slopes and small blades behind) %.2f"%(ok.sum(),1-rest.sum()/ok.sum(),rest.sum()/ok.sum()))
# --- outlines behind other pieces
back_nose=part(nd.binary_opening((Bm>165)&ok&(np.arange(256)[:,None]>100)&(np.arange(256)[:,None]<172),disc(3)),at(143,125)); hole_r=part((Bm<112)&ok,at(181,167)); hole_l=part((Bm<118)&ok,at(101,163))
iou=lambda a,b:(a&b).sum()/(a|b).sum(); face_whole=nd.binary_fill_holes(part(cut(66,6)|cut(45)|V["face"],at(133,180)))
print("the same outline at the front and at the back (1 = identical): nose %.2f, right eye %.2f, left eye %.2f; left eye's hollow lying inside its front outline %.2f"%(iou(V["nose"],back_nose),iou(V["right eye"],hole_r),iou(V["left eye and tail"],hole_l),(hole_l&V["left eye and tail"]).sum()/max(hole_l.sum(),1)))
print("\npiece | places | front (10-90%) | back, middle value (10-90%) | thickness | back just outside it | its own back?"); rows=[]
for n,m in V.items():
    e=nd.binary_erosion(m,disc(2)); e=e if e.sum()>30 else m; b=e&({"nose":back_nose,"right eye":hole_r,"left eye and tail":hole_l}.get(n,e)); ring=nd.binary_dilation(m,disc(9))&~nd.binary_dilation(m,disc(4))&ok
    f=np.percentile(Fm[e],[10,50,90]); k=np.percentile(Bm[b],[10,50,90]); o=np.median(Bm[ring]); out=(nd.binary_dilation(m,disc(4))&~m&~ok).sum()/max((nd.binary_dilation(m,disc(4))&~m).sum(),1)
    mine="hidden" if n=="fold under the nose" else "yes" if abs(k[1]-o)>15 or out>.4 else "hidden"   # the fold: set by eye, what lies behind it is the nose and a small spike
    slope="sloping" if k[2]-k[0]>25 else "flat"
    y,x=np.nonzero(m); rows.append([n,int(m.sum()),*f.round().astype(int),*k.round().astype(int),int(round(k[1]-f[1])),int(o),mine,slope,int(x.min()),int(x.max()),int(255-y.max()),int(255-y.min())]); r=rows[-1]
    print("%-24s | %5d | %3d (%d-%d) | %3d (%d-%d) | %3d | %3d | %s, %s | red %d-%d, green %d-%d"%(n,r[1],r[3],r[2],r[4],r[6],r[5],r[7],r[8],r[9],mine,slope,*r[12:]))
csv.writer(open(O+"/dual-pieces.tsv","w"),delimiter="\t").writerows([["piece","places","front10","front","front90","back10","back","back90","thickness","back_outside","own_back","back_shape","red_from","red_to","green_from","green_to"]]+rows)
def rim(m): 
    f=plt.figure(); c=plt.contour(np.pad(nd.gaussian_filter(np.pad(m,3).astype(float),1.3),0),[.5]).allsegs[0]; plt.close(f); return [s-3 for s in c if len(s)>12]
with open(O+"/dual-outlines.tsv","w") as f:
    f.write("piece\tring\tred\tgreen\n")
    for n,m in V.items():
        for j,s in enumerate(rim(m)):
            for x,y in s[::2]: f.write("%s\t%d\t%.1f\t%.1f\n"%(n,j,x,255-y))
# --- the two explanations, scored alike
G2=128; dn=lambda a,f:f(np.stack([a[::2,::2],a[1::2,::2],a[::2,1::2],a[1::2,1::2]]),0); zz=np.arange(G2)*2+1
def score(f,b,extra=None):
    okk=~np.isnan(f); s=(zz>=np.where(okk,f,999)[...,None])&(zz<=np.maximum(np.where(okk,b,-1),np.where(okk,f+2,-1))[...,None])
    if extra is not None: s|=extra
    p=np.pad(s,1); sk=p&~nd.binary_erosion(p); d=nd.distance_transform_edt(~sk)*2; return (d[(255-U[:,1])//2+1,U[:,0]//2+1,U[:,2]//2+1]<=6).mean()
f2=np.where(ok,Fm,np.nan)[::2,::2]; b2=np.where(ok,Bm,np.nan)[::2,::2]
print("\nshare of DUAL's points within 6 levels of the model's surface")
s=[(score(f2,np.full_like(f2,c)),c) for c in range(60,256,8)]; print("  one picture into height, DUAL's own front, flat back: best %.2f (back at %d)"%max(s))
s=[(score(f2,2*c-f2),c) for c in range(40,220,6)]; print("  one picture into height, DUAL's own front, mirrored back: best %.2f (mirror at %d)"%max(s))
s1=np.zeros((G2,G2,G2),bool)
for r in rows:
    m=V[r[0]][::2,::2]; s1|=m[...,None]&(zz>=r[3])&(zz<=r[6])
print("  separate flat pieces, each with one front and one back (%d pieces): %.2f"%(len(rows),score(np.full((G2,G2),np.nan),np.zeros((G2,G2)),s1)))
print("  for comparison, DUAL's own front and DUAL's own back: %.2f"%score(f2,b2))
sd=lambda v:"%.0f"%((np.percentile(v,90)-np.percentile(v,10))/2.56); print("  spread (sd-like, from the 10-90%% range) of the back: %s; of front + back, halved: %s; of the thickness: %s.  Needed: under 10"%(sd(Bm[ok]),sd((Bm+Fm)[ok]/2),sd((Bm-Fm)[ok])))
fl=np.zeros(256); v=Fm[flat]; h=np.histogram(v,np.arange(0,261,5))[0]; print("  front sheets by depth, steps of 5:",{int(i*5):int(c) for i,c in enumerate(h) if c>300}); v=Bm[ok&(nd.maximum_filter(np.where(ok,Bm,-50),3)-nd.minimum_filter(np.where(ok,Bm,-50),3)<7)]; h=np.histogram(v,np.arange(0,261,5))[0]; print("  back sheets by depth, steps of 5: ",{int(i*5):int(c) for i,c in enumerate(h) if c>300})
# --- pictures
TONE={"spikes":"#8fa3b8","brim":"#c9b458","face":"#ecd9c0","front":"#d9574a"}
def layer(n): 
    f=[r[3] for r in rows if r[0]==n][0]; return "front" if f<35 else "face" if f<95 else "brim" if f<160 else "spikes"
fig,ax=plt.subplots(4,5,figsize=(17,16.5)); 
for a,r in zip(ax.flat,rows):
    m=face_whole if r[0]=="face" else V[r[0]]; a.contourf(np.arange(256),255-np.arange(256),nd.gaussian_filter(ok*1.,1),[.5,2],colors=["#e9e9e6"]); 
    for s in rim(m): a.fill(s[:,0],255-s[:,1],color=TONE[layer(r[0])],ec="#222",lw=1.3)
    a.set_title("%s\nfront %d, back %s\nthickness %s"%(r[0],r[3],("%d%s"%(r[6]," (sloping)" if r[11]=="sloping" else "")) if r[10]=="yes" else "hidden (%d here)"%r[6],r[8] if r[10]=="yes" else "at most %d"%r[8]),fontsize=11)
for a in ax.flat: a.set_aspect("equal"); a.set_xlim(-3,259); a.set_ylim(-3,259); a.axis("off")
plt.tight_layout(); plt.savefig(O+"/dual-pieces.png",dpi=75); plt.close()
order=sorted(rows,key=lambda r:-r[3]); fig,a=plt.subplots(figsize=(11,11.4))
def fill(m,c,z,dash=False,lw=1.8):
    for s in rim(m):
        if dash:
            q=far[s[:,1].round().astype(int).clip(0,255),s[:,0].round().astype(int).clip(0,255)]<4; s=np.where(q[:,None],np.nan,s); a.plot(s[:,0],255-s[:,1],color="#333",lw=1.1,ls=(0,(4,3)),zorder=50)
        else: a.fill(s[:,0],255-s[:,1],fc=c,ec="#1b1b1b",lw=lw,zorder=z,joinstyle="round")
fill(rest&(Fm>150),"#6d8096",1)
c0=cut(182,6); L0,k0=nd.label(c0); c0=np.isin(L0,[i for i in range(1,k0+1) if 255-np.nonzero(L0==i)[0].mean()>135]); hid=[c0,cut(121,6)]
edge=np.zeros_like(ok)
for m in V.values(): edge|=m^nd.binary_erosion(m)
far=nd.distance_transform_edt(~(edge|~ok))
fill(hid[0],TONE["spikes"],2); fill(hid[1],TONE["brim"],3)
for r in order:
    if r[3]>=35: fill(V[r[0]] if r[0]!="face" else face_whole,TONE[layer(r[0])],4 if layer(r[0])!="face" else 5)
for r in order:
    if r[3]<35: fill(V[r[0]],{"mouth":"#b8322a"}.get(r[0],TONE["front"]) if r[0]!="fold under the nose" else "#e58a7a",6)
fill(hid[0],None,0,True); fill(hid[1],None,0,True)
a.set_aspect("equal"); a.set_xlim(-3,259); a.set_ylim(-3,259); a.axis("off"); a.set_title("DUAL's front as flat cut-outs. Solid lines: edges you can see. Dashed: edges hidden behind a nearer piece.\nThe colors only mark the depth: red 0-20, skin about 60, yellow about 110, blue 170 and beyond.",fontsize=11); plt.tight_layout(); plt.savefig(O+"/dual-drawing.png",dpi=95)
