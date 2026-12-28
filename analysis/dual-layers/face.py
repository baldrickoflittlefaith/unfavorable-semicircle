# usage: python face.py OUTDIR > face.txt      needs scipy, PIL, matplotlib
import sys,numpy as np,matplotlib
from PIL import Image
from scipy import ndimage as nd
O=sys.argv[1]; P=np.array(Image.open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(int); P=P[P.max(1)>6]; U=np.unique(P,axis=0)
print("a) share of points standing in walls along each axis (cell 3x3, 12 or more different levels within any 30)")
for a,c in enumerate("red green blue".split()):
    o=[k for k in range(3) if k!=a]; G=np.zeros((86,86,256),bool); G[U[:,o[0]]//3,U[:,o[1]]//3,U[:,a]]=1; run=nd.uniform_filter1d(G.astype(float),31,axis=2,mode="constant")*31
    w=run[U[:,o[0]]//3,U[:,o[1]]//3,U[:,a]]; print("  %-5s %.2f"%(c,(w>=12).mean()))
# front = low blue.  first surface met from the front, gaps in the colour grid filled from neighbours
def first(sign):
    z=np.full((256,256),np.nan); b=U[:,2] if sign>0 else 255-U[:,2]
    t=np.full((256,256),999); np.minimum.at(t,(255-U[:,1],U[:,0]),b); z=np.where(t<999,t,np.nan); idx=nd.distance_transform_edt(np.isnan(z),return_distances=False,return_indices=True); full=z[tuple(idx)]
    near=nd.binary_closing(np.pad(~np.isnan(z),6),iterations=3)[6:-6,6:-6]; m=nd.minimum_filter(np.where(near,full,999),3); m=nd.median_filter(m,5); return np.where(near,m,np.nan)
F=first(1); B=first(-1)
print("b) features that stand out in front (first surface under blue 40)"); L,n=nd.label(F<40)
for i in range(1,n+1):
    m=L==i; a=m.sum()
    if a<150: continue
    d=nd.distance_transform_edt(m); print("  piece at red %.0f green %.0f, area %d: median blue at 1-3, 3-6, 6-10, 10+ from its edge:"%(np.nonzero(m)[1].mean(),255-np.nonzero(m)[0].mean(),a),[round(float(np.median(F[m&(d>p)&(d<=q)])),1) for p,q in((0,3),(3,6),(6,10),(10,99)) if (m&(d>p)&(d<=q)).sum()>10])
def draw(H,flip):
    b=~np.isnan(H); s=nd.gaussian_filter(np.where(b,H,0.),1.)/np.maximum(nd.gaussian_filter(b*1.,1.),.01); s=-s; gy,gx=np.gradient(s); N=1/np.sqrt(1+.05*(gx**2+gy**2)); lit=np.clip(N*(.62-.16*gx-.16*gy)+.25*N,.05,1.2)
    k=(1-np.where(b,H,0)/255.)*.85+.15; g=np.where(b,np.clip(lit*k,0,1),0.)[...,None]; col=matplotlib.colormaps["turbo"](np.where(b,1-H/255.,0))[...,:3]*b[...,None]*np.clip(.45+.65*lit,0,1)[...,None]
    im=np.concatenate([np.repeat(g,3,2),col],1) if not flip else np.concatenate([np.repeat(g,3,2)[:,::-1],col[:,::-1]],1); return Image.fromarray((im*255).clip(0,255).astype("u1")).resize((1400,700),Image.BICUBIC)
draw(F,False).save(O+"/face-front.png"); draw(F,True).save(O+"/face-front-mirrored.png"); draw(B,False).save(O+"/face-back.png")
