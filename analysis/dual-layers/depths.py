# usage: python depths.py OUTDIR > depths.txt
import sys,numpy as np,matplotlib
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree
O=sys.argv[1]; P=np.array(Image.open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(int); P=P[P.max(1)>6]; U=np.unique(P,axis=0)
T=cKDTree(U); n=T.query_ball_point(U,6,return_length=True)-1; print("neighbours within 6 levels: median %d, 1 in 100 has under %d | loose points (under 4): %.3f%%"%(np.median(n),np.percentile(n,1),100*(n<4).mean()))
def solid(c):
    m=256//c+8; g=np.zeros((m,)*3,bool); q=U//c+4; g[q[:,0],q[:,1],q[:,2]]=1; g=nd.binary_closing(g,nd.generate_binary_structure(3,3),iterations=1)
    # the object is cut off at 0 and 255: close those six ends so that the inside can be filled
    s=nd.binary_fill_holes(g); return g,s
for c in (4,5,6):
    g,s=solid(c); print("cubes of %d: surface %d, filled %d, inside share %.2f"%(c,g.sum(),s.sum(),1-g.sum()/s.sum()))
    if c==5: S=s
k=np.diff(np.pad(S,((0,0),(0,0),(1,1))).astype(int),axis=2); cnt=(k==1).sum(2); th=S.sum(2)*5; on=cnt>0
print("solid pieces met on a line from front to back:",{int(i):round(float((cnt[on]==i).mean()),2) for i in np.unique(cnt[on])})
b=np.full((256,256),0); D=[[] for _ in range(1)]
f=U[:,0]//6*43+U[:,1]//6; lev=[]
for v in np.unique(f):
    z=np.sort(U[f==v,2]); lev.append(1+(np.diff(z)>12).sum())
lev=np.array(lev); print("separate depths holding points in a 6 x 6 patch:",{int(i):round(float((lev==i).mean()),2) for i in np.unique(lev)})
def im(a,cm): a=np.rot90(a.astype(float)); a=nd.zoom(a,9,order=1); return Image.fromarray((matplotlib.colormaps[cm](np.clip(a,0,1))[...,:3]*255).astype("u1"))
h=np.zeros((256,256)); np.add.at(h,(P[:,0],P[:,1]),1); h=nd.gaussian_filter(h,2.2); x=np.log1p(h/np.median(h[h>.05])); x=Image.fromarray((np.clip(np.rot90(x)/np.percentile(x,99.7),0,1)*255).astype("u1")).resize((540,540),1).convert("RGB")
z=np.zeros((256,256)); w=np.zeros((256,256)); np.add.at(z,(P[:,0],P[:,1]),P[:,2]); np.add.at(w,(P[:,0],P[:,1]),1); mz=nd.gaussian_filter(z,2.2)/np.maximum(nd.gaussian_filter(w,2.2),1e-3); ok=nd.gaussian_filter(w,2.2)>.4; m=Image.fromarray((np.where(np.rot90(ok),255-np.rot90(mz),0)).clip(0,255).astype("u1")).resize((540,540),1).convert("RGB")
t=im(th/255,"gray").resize((540,540),1); c=im(cnt/4,"viridis").resize((540,540),0)
W=Image.new("RGB",(4*546,560)); d=ImageDraw.Draw(W)
for j,(a,l) in enumerate(((x,"All depths added together, like an X-ray"),(m,"Depths averaged (blended). Bright = near"),(t,"How thick the solid is. Bright = thick"),(c,"Pieces met from front to back"))): W.paste(a,(j*546,20)); d.text((j*546+5,4),l,fill="white")
W.save(O+"/depths.png")
print("how thick the solid is, front to back, in levels (median of a 15 x 15 patch):")
for nme,r,g in(("nose",143,130),("right eye",178,167),("left eye",97,164),("mouth",120,73),("face, between the eyes",133,180),("face, right of the nose",193,125),("top spike",125,240)):
    a,b_=r//5+4,g//5+4; q=th[a-1:a+2,b_-1:b_+2]; f0=[int(np.nonzero(S[i,j])[0].min()*5-20) for i in range(a-1,a+2) for j in range(b_-1,b_+2) if S[i,j].any()]; print("  %-24s thickness %.0f, front at %.0f"%(nme,np.median(q),np.median(f0)))
x.resize((1100,1100),1).save(O+"/xray.png")
