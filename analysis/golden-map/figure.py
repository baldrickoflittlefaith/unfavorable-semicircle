"Lines and outline in the Europe placement, and the figure. usage: figure.py FOLDER OUT.png"
import sys, numpy as np, torch
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt
from lib import *
import shapes as S
D,out=sys.argv[1:3]; q=np.load(D+"/earth-fit.npz"); Fi=dict(zip(q["keys"].tolist(),q["rows"])); Z=np.load(D+"/shapes.npz"); w=World(D+"/worlds/earth.npz"); X,Y,ny,nx=cells(1); PR=("equal-area","plate","mercator","conic","orthographic","polar N","polar S"); rng=np.random.default_rng(4)
T=Z["PANEL|T"][0]>.5; Wt=Z["PANEL|W"][0]>.5; ln=Z["PANEL|T"][3]>.5
def lay(r,dlo=0,dla=0):
    r=torch.tensor(r,device=dev,dtype=torch.float32); s=r[7].exp(); x,y=bend(X[None],Y[None],r[None,9:]); f=int(r[3]); sx,sy=(1,-1,-1,1)[f],(1,-1,1,-1)[f]; u,v=turn(x*sx*s,y*sy*s,r[None,8:9]); L=w.sample(w.blur(max(float(s)/nx,11.),float(s)),*place(PR[int(r[2])],r[None,5:6]+dlo,r[None,6:7]+dla,u,v))
    return L[:,0].view(2,ny,nx).cpu().numpy()
def edge(b): e=np.zeros(b.shape,bool); e[:,1:]|=b[:,1:]!=b[:,:-1]; e[1:]|=b[1:]!=b[:-1]; return e
def measure(L):
    land=L[0]>.5; c=edge(land); a=edt(~c)[edge(T)&Wt].mean() if c.any() else 99; l=np.corrcoef(L[1][Wt],ln[Wt])[0,1]; return a,l,(land==T)[Wt].mean()
for k in ("rigid","bent"):
    r=Fi[f"europe|PANEL|0|0|{k}"]; m=measure(lay(r)); s=np.exp(r[7])/R; n=np.array([measure(lay(r,rng.uniform(-.4,.4)*s/np.cos(r[6]),rng.uniform(-.4,.4)*s)) for _ in range(400)])
    print(k,"Europe placement: outline to coast %.1f pixels, lines with coast+borders+rivers r %.3f, same land/red %.1f%%"%(m[0],m[1],100*m[2]),"| moved: outline median %.1f best %.1f; lines median %.3f best %.3f, as good %.0f%%"%(np.median(n[:,0]),n[:,0].min(),np.nanmedian(n[:,1]),np.nanmax(n[:,1]),100*np.mean(n[:,1]>=m[1])))
    b=measure(lay(Fi[f"top|PANEL|0|0|{k}"])); print("   best place of the whole world: outline %.1f pixels, lines r %.3f, same %.1f%%"%(b[0],b[1],100*b[2]))
def big(a): return Image.fromarray(a.astype(np.uint8)).resize((nx*2,ny*2),0)
p=S.P["PANEL"]; f1=big(np.clip(p*1.25+12,0,255)); red=np.where(T[...,None],(110,24,24),(12,12,12)); red=np.where((~Wt)[...,None],(45,60,45),red); e=edge(T); a=red.copy(); a[e]=(235,90,80); f2=big(a); d=ImageDraw.Draw(f2); L=np.load(D+"/lines.npz")
for k in L.files: d.line([(x*2+1,y*2+1) for y,x in L[k]],fill=(170,240,150),width=3)
def over(key):
    l=lay(Fi[key])[0]>.5; im=red.copy(); c=edge(l); c=c|np.roll(c,1,0)|np.roll(c,1,1); im[l]=im[l]*.75+np.array((30,45,70)); im[c]=(130,200,255); return big(im)
f3,f4=over("europe|PANEL|0|0|bent"),over("top|PANEL|0|0|rigid"); ft=ImageFont.load_default(17); g=34; I=Image.new("RGB",(nx*4+36,(ny*2+g)*2+14),(12,12,12)); d=ImageDraw.Draw(I)
for i,(im,t) in enumerate(((f1,"The panel, dots brightened"),(f2,"Shapes found without a map: red areas, lines (green), clumps (dark green)"),(f3,"Best placing in Europe: western Europe, 1,830 km wide. Blue: coast"),(f4,"Best unbent placing in the world: southern Mexico, 810 km wide"))):
    x,y=12+(i%2)*(nx*2+12),(i//2)*(ny*2+g)+g; I.paste(im,(x,y)); d.text((x,y-26),t,fill=(225,225,225),font=ft)
I.save(out,optimize=True); print(I.size)
