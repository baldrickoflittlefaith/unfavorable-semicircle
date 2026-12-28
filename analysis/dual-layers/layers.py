# usage: python layers.py OUTDIR > layers.txt     needs scipy, PIL.  Marks: CHECKS.txt
import sys,numpy as np
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf, binary_dilation
O=sys.argv[1]; P=np.array(Image.open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(float)
P=P[P.max(1)>6]; U=np.unique(P,axis=0); print("points",len(P),"different",len(U),"range",U.min(0),U.max(0))
V=U+np.random.default_rng(0).uniform(-.5,.5,U.shape); T=cKDTree(V); r=np.random.default_rng(1).choice(len(V),40000,replace=False); d,i=T.query(V[r],40)
Q=V[i]-V[i].mean(1,keepdims=True); w,e=np.linalg.eigh(np.einsum("nki,nkj->nij",Q,Q)); n=np.abs(e[:,:,0]); good=w[:,0]<.12*w[:,1]; print("places that are clearly a surface: %.2f, patch radius %.1f levels"%(good.mean(),np.median(d[:,-1])))
for a,c in enumerate("red green blue".split()):
    m=n[good,a]; f=m>np.cos(np.radians(15)); s=m<np.sin(np.radians(15)); print("%-5s flat %.2f wall %.2f between %.2f"%(c,f.mean(),s.mean(),1-f.mean()-s.mean()),end=" | ")
    h=np.bincount(V[r][good][f][:,a].round().astype(int).clip(0,255),minlength=256); print("10 fullest levels hold %.2f of flat points:"%(np.sort(h)[-10:].sum()/max(h.sum(),1)),sorted(np.argsort(-h)[:10].tolist()))
def sl(ax,lo,hi):
    o=[k for k in range(3) if k!=ax]; q=U[(U[:,ax]>=lo)&(U[:,ax]<hi)][:,o].astype(int); g=np.zeros((256,256),bool); g[255-q[:,1],q[:,0]]=1; return g
for ax,c in enumerate("red green blue".split()):
    o=[binary_dilation(sl(ax,k,k+4),iterations=2) for k in range(0,256,4)]; v=[(a&b).sum()/max((a|b).sum(),1) for a,b in zip(o,o[1:])]; print(c,"overlap of neighbouring slices, each 4 levels:",[round(float(x),2) for x in v if x>0])
W=Image.new("RGB",(8*262,4*276)); D=ImageDraw.Draw(W)
for k in range(32):
    g=binary_dilation(sl(2,k*8,k*8+8)); W.paste(Image.fromarray((g*255).astype("u1")),((k%8)*262,(k//8)*276+14)); D.text(((k%8)*262+4,(k//8)*276+2),"blue %d-%d"%(k*8,k*8+7),fill="#ff0")
W.save(O+"/slices-blue.png")
def view(ax,sign):                                    # nearest surface along an axis, lit, coloured by depth
    o=[k for k in range(3) if k!=ax]; q=U.astype(int); z=np.full((256,256),-1.); s=sign*q[:,ax]+(0 if sign>0 else 255); np.maximum.at(z,(255-q[:,o[1]],q[:,o[0]]),s.astype(float))
    for _ in range(2):
        m=z<0; p=np.pad(z,1,constant_values=-1); nb=np.max([p[1:-1,:-2],p[1:-1,2:],p[:-2,1:-1],p[2:,1:-1]],0); cnt=sum((x>=0).astype(int) for x in (p[1:-1,:-2],p[1:-1,2:],p[:-2,1:-1],p[2:,1:-1])); z[m&(cnt>=3)]=nb[m&(cnt>=3)]
    b=z>=0; s=gf(np.where(b,z,0),.8)/np.maximum(gf(b*1.,.8),.01); gy,gx=np.gradient(s); L=np.clip(.75-.18*gx-.18*gy,.15,1.25)/np.sqrt(1+.02*(gx**2+gy**2)); g=np.where(b,z,0)/255
    lit=np.clip(L*200,0,255)*b; import matplotlib; col=matplotlib.colormaps["turbo"](g)[...,:3]*255*b[...,None]
    return Image.fromarray(np.repeat(lit[...,None],3,2).astype("u1")).resize((640,640),1),Image.fromarray(col.astype("u1")).resize((640,640),0)
W=Image.new("RGB",(4*646,2*646))
for j,(ax,s) in enumerate(((2,1),(2,-1),(0,1),(1,1))):
    a,b=view(ax,s); W.paste(a,(j*646,0)); W.paste(b,(j*646,646))
W.save(O+"/views.png")
