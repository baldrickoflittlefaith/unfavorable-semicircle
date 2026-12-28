"Shapes of the panels, without any map. usage: shapes.py OUT.npz  (run from the project folder)"
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, label, zoom
G=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)
H=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3)[:,np.arange(750)%15!=8].astype(int)
h,w=288,382
def otsu(d):
    v=np.histogram(d,256,(0,d.max()))[0].astype(float); x=(np.arange(256)+.5)/256*d.max(); a=v.cumsum(); m=(v*x).cumsum(); t=a[-1]; M=m[-1]
    b=(M*a/t-m)**2/np.maximum(a*(t-a),1); return x[np.argmax(b)]
y,x=np.mgrid[:h,:w]; first=~((y%2==1)&(x%2==1))
def dens(m,s,ok=None): ok=np.ones(m.shape,bool) if ok is None else ok; return gf((m&ok).astype(float),s)/np.maximum(gf(ok.astype(float),s),1e-6)
def cut(m,s=4,ok=None): d=np.sqrt(dens(m,s,ok)); return d>otsu(d)
def lines(gr):
    "green or yellow dots: dense clumps (wide density) taken out, then narrow density cut"
    big=dens(gr,8); clump=big>otsu(big[big>0.01]); d=dens(gr,2.5)*~clump; return d>otsu(d[d>0.003]),clump
def targets(p,main=False):
    r,g,b=p[...,0],p[...,1],p[...,2]; red=(r>64)&(g<64)&(b<64); gr=g>64; lit=p.max(-1)>64; L,cl=lines(gr); one=np.ones((h,w))
    if main:
        R=cut(red,4,first); return [(R,1.-cl),(R,one),(cut(lit,4,first),one),(L,1.-cl)],red,gr,cl
    return [(cut(red if red.mean()>.005 else r>64),one),(cut(gr),one),(cut(lit),one),(L,1.-cl)],red,gr,cl
def crop(a,y0,x0): return a[y0:y0+h,x0:x0+w]
P={"PANEL":crop(G,386,386),"G top left":crop(G,44,0),"G top right":crop(G,44,386),"G bottom left":crop(G,386,0),
   "H top left":crop(H,16,0) if True else None,"H top right":crop(H,16,318),"H bottom":crop(H,400,160)}
if __name__=="__main__":
    out={}
    for k,p in P.items():
        t,red,gr,cl=targets(p,k=="PANEL"); out[k+"|T"]=np.array([a for a,_ in t],np.float32); out[k+"|W"]=np.array([b for _,b in t],np.float32)
        print(k,"shares of the four targets",[round(float(a.mean()),3) for a,_ in t],"clumps",round(float(cl.mean()),3))
    p=P["PANEL"]; t,red,gr,cl=targets(p,True); R=t[0][0]
    print("red dots per pixel inside / outside the red areas",round(red[first&R].mean(),4),round(red[first&~R].mean(),4))
    # uncertainty of the outline: dots drawn again (each kept or doubled at random), 200 times
    rng=np.random.default_rng(1); f=np.zeros((h,w))
    for _ in range(200):
        n=rng.poisson(1,(h,w)); d=np.sqrt(gf(red*first*n*1.,4)/gf(first*1.,4)); f+=d>otsu(d)
    f/=200; out["PANEL|sure"]=f.astype(np.float32); out["PANEL|clump"]=cl
    print("share of the panel surely red (over 95%)",round((f>.95).mean(),3),"surely not (under 5%)",round((f<.05).mean(),3),"between",round(((f>=.05)&(f<=.95)).mean(),3))
    lab,n=label(~(f>.5)); s=np.bincount(lab.ravel())[1:]
    for i in np.argsort(-s)[:8]:
        yy,xx=np.where(lab==i+1); print("  dark area",s[i],"pixels, rows",yy.min(),yy.max(),"columns",xx.min(),xx.max())
    np.savez_compressed(sys.argv[1],**out)
