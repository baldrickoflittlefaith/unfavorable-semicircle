"""Ten picture operations against six facts of BRING   -> tools.txt.   PY -B tools.py FOLDER_FOR_TEMPORARY_FILES"""
import sys,subprocess; sys.path[:0]=["analysis/turned-cause"]
from decode import *
from PIL import Image
T=sys.argv[1]; rng=np.random.default_rng(12); S0=np.where(ok[...,None]&(P>=0),P,-1.); 
for _ in range(9):
    for d in rng.permutation([(0,1),(1,0),(0,-1),(-1,0)]): q=np.roll(S0,tuple(d),(0,1)); S0=np.where(S0<0,q,S0)
S0=np.clip(S0,0,1); R=np.rot90(S0); col=(S0.max(2)!=S0.min(2))[...,None]
def magick(a,b,*o):
    Image.fromarray((a*255).round().astype(np.uint8)).save(T+"/a.png"); Image.fromarray((b*255).round().astype(np.uint8)).save(T+"/b.png")
    v=subprocess.run(["magick",*[{"A":T+"/a.png","B":T+"/b.png"}.get(i,i) for i in o],"-depth","8","rgb:-"],capture_output=True,stdin=subprocess.DEVNULL).stdout; return np.frombuffer(v,np.uint8).reshape(n,n,3)/255.
k=rng.random((n,n,1))<.38; lum=(S0@np.array([.299,.587,.114]))[...,None]; mean=.82*S0+.18*R; half=.5*S0+.5*R
OPS={"BRING itself":np.nan_to_num(X),"turned layer at 18%":mean,"turned layer at 18%, random 38%":np.where(k,mean,S0),"dissolve, 38% of the pixels whole":np.where(k,R,S0),"kaleidoscope, mean of four turns":(S0+R+np.rot90(S0,2)+np.rot90(S0,3))/4,
 "layer with a brightness mask, 58%":(1-.58*lum)*S0+.58*lum*R,"layer with a saturation mask, random 38%":np.where(k,np.where(col,.42*S0+.58*R,mean),S0),"turned twice with resampling, laid at 50%":None,"half and half, six levels, dithered":None,"half and half, web colours, dithered":None,"turned layer at 18% in HSL":None}
OPS["turned twice with resampling, laid at 50%"]=.5*S0+.5*magick(S0,S0,"A","-virtual-pixel","edge","-distort","SRT","-45","-distort","SRT","-45")
OPS["half and half, six levels, dithered"]=magick(half,half,"A","-dither","FloydSteinberg","-posterize","6"); OPS["half and half, web colours, dithered"]=magick(mean,mean,"A","-dither","FloydSteinberg","-posterize","6")
import colorsys
def hsl(p,c): a,b=colorsys.rgb_to_hls(*p),colorsys.rgb_to_hls(*c); return colorsys.hls_to_rgb(*(.82*np.array(a)+.18*np.array(b)))
OPS["turned layer at 18% in HSL"]=np.array([[hsl(S0[i,j],R[i,j]) for j in range(n)] for i in range(n)])
TX=np.rot90(S0); tw,tb=TX.min(2)==1,TX.max(2)==0
def lk(u,v): return np.corrcoef(u[ok],v[ok])[0,1]
for nm,V in OPS.items():
    v=V[ok]; mi=(v>.09)&(v<.91); L=np.array([.18,.42,.58,.82]); f1=(abs(v[mi][:,None]-L).min(1)<.04).mean() if mi.any() else 0; own=S0; df=abs(V-S0).max(2)>.09; b,w=ok&~col[...,0]&(S0.max(2)==0),ok&~col[...,0]&(S0.min(2)==1); c=ok&col[...,0]
    sh=lambda m:float(np.median(abs(V-S0).max(2)[m])) if m.any() else np.nan; g=(b&tw)|(w&tb); cg=c&(tw|tb); f2=(sh(g&df),sh(cg&df)); z=V.mean(2); sm=lambda a:a-(lambda o,e:(G(np.where(o,a,0),4)/np.maximum(G(o*1.,4),1e-3)))(ok,0)
    from scipy.ndimage import gaussian_filter as G
    y1=sm(z); q,h=lk(y1,np.rot90(y1)),lk(y1,np.rot90(y1,2)); f4=df[cg].mean(); f5=(df[g&BLK].mean(),df[g&~BLK].mean()); lit=((V>.09)&(V<.3)).sum(2); hi=((V>.7)&(V<.91)).sum(2); d1=b&tw&df; d2=w&tb&df; f6=(np.isin(lit[d1],(1,2)).mean() if d1.any() else 0,np.isin(hi[d2],(1,2)).mean() if d2.any() else 0)
    r=[f1>=.8,.15<=f2[0]<=.21 and .54<=f2[1]<=.61,q>.05 and h<q/3,.3<=f4<=.45,f5[0]<.1 and f5[1]>.35,f6[0]>.15 and f6[1]<.03]
    print("%-42s met %d of 6 %s"%(nm,sum(r),"".join("x" if i else "-" for i in r)),"| steps %.2f shares %.2f %.2f quarter %.3f half %.3f coloured mixed %.2f grey in block %.2f outside %.2f tints dark %.2f light %.2f"%(f1,*f2,q,h,f4,*f5,*f6))
