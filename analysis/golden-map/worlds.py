"Earth and invented worlds as pictures of 3600 x 1800 (0.1 degree): land, and lines (coast, borders, rivers). usage: worlds.py NE50 NE110 OUTFOLDER N"
import sys, json, numpy as np
from PIL import Image, ImageDraw
import torch, torch.nn.functional as TF
from scipy.spatial import cKDTree
Image.MAX_IMAGE_PIXELS=None; F=4; W0,H0=3600,1800
def px(c): return [((x+180)*W0*F/360,(90-y)*H0*F/180) for x,y,*_ in c]
def geoms(f):
    for q in json.load(open(f))["features"]:
        g=q["geometry"]
        if g: yield g["type"],g["coordinates"]
def small(im): return np.asarray(im.resize((W0,H0),Image.BOX),np.float32)/255
def earth(ne50,ne):
    im=Image.new("L",(W0*F,H0*F)); d=ImageDraw.Draw(im)
    for fn,v in (("land",255),("lakes",0)):
        for t,c in geoms(f"{ne50}/{fn}.geojson"):
            for poly in ([c] if t=="Polygon" else c):
                d.polygon(px(poly[0]),fill=v)
                for hole in poly[1:]: d.polygon(px(hole),fill=255-v)
    land=small(im); im=Image.new("L",(W0*F,H0*F)); d=ImageDraw.Draw(im)
    for fn in ("admin_0_boundary_lines_land","rivers_lake_centerlines"):
        for t,c in geoms(f"{ne}/{fn}.geojson"):
            for l in ([c] if t=="LineString" else c): d.line(px(l),fill=255,width=F*2)
    return land,np.maximum(small(im),coast(land))
def coast(land):
    b=land>.5; e=np.zeros_like(b); e[:,1:]|=b[:,1:]!=b[:,:-1]; e[1:]|=b[1:]!=b[:-1]; e[1:,:]|=False; return e.astype(np.float32)
la,lo=np.meshgrid(np.radians(90-(np.arange(H0)+.5)*180/H0),np.radians((np.arange(W0)+.5)*360/W0-180),indexing="ij"); area=np.cos(la)
XT=None
XYZ=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],0).astype(np.float32); R=6371.
def noise(rng,H,L0):
    "sum of octaves of smooth random noise in space, wavelengths L0, L0/2 ... 20 km, amplitude (wavelength)^H"
    global XT
    if XT is None: XT=torch.as_tensor(XYZ).cuda()
    o=torch.zeros(XYZ.shape[1:],device="cuda"); L=L0
    while L>20:
        Q=torch.as_tensor(np.linalg.qr(rng.normal(size=(3,3)))[0].astype(np.float32)).cuda(); g=torch.as_tensor(rng.normal(size=(64,64,64)).astype(np.float32)).cuda(); g=TF.pad(g[None,None],(0,1,0,1,0,1),mode="circular")
        p=(torch.tensordot(Q,XT,1)*(R/L*2)+torch.as_tensor(rng.uniform(0,64,3).astype(np.float32)).cuda()[:,None,None])%64
        o+=TF.grid_sample(g,(p/32-1).permute(1,2,0)[None,None],mode="bilinear",align_corners=True)[0,0,0]*(L/L0)**H; L/=2
    return o.cpu().numpy()
D=np.array([30,60,120,250,500,1000,2000,4000.])
def pairs(rng,n=400000):
    a=rng.normal(size=(3,n)); a/=np.linalg.norm(a,axis=0); t=rng.normal(size=(3,n)); t-=a*(a*t).sum(0); t/=np.linalg.norm(t,axis=0); return a,t
def at(land,p): return land[np.clip(((90-np.degrees(np.arcsin(np.clip(p[2],-1,1))))*H0/180).astype(int),0,H0-1),((np.degrees(np.arctan2(p[1],p[0]))+180)*W0/360).astype(int)%W0]>.5
def struct(land):
    a,t=pairs(np.random.default_rng(0)); s=at(land,a); return np.array([(s!=at(land,a*np.cos(d/R)+t*np.sin(d/R))).mean() for d in D])
def cutland(f,share):
    i=np.argsort(f.ravel()); c=area.ravel()[i].cumsum(); return (f>f.ravel()[i[np.searchsorted(c,(1-share)*c[-1])]]).astype(np.float32)
def invented(seed,H,L0,share,cells):
    rng=np.random.default_rng(1000+seed); land=cutland(noise(rng,H,L0),share)
    c=rng.normal(size=(cells,3)); c/=np.linalg.norm(c,axis=1)[:,None]; q=XYZ+np.stack([noise(rng,.7,1500.)*.02 for _ in range(3)])
    own=cKDTree(c).query(q.reshape(3,-1).T,workers=1)[1].reshape(H0,W0); e=np.zeros((H0,W0),bool); e[:,1:]|=own[:,1:]!=own[:,:-1]; e[1:]|=own[1:]!=own[:-1]
    return land,np.maximum(coast(land),e*land)
if __name__=="__main__":
    ne50,ne110,out,N=sys.argv[1:5]; land,ln=earth(ne50,ne50); _,ln2=earth(ne50,ne110)
    share=(land*area).sum()/area.sum(); S=struct(land); print("Earth: land share",round(share,3),"land/sea differ at",D,"km:",S.round(4))
    np.savez_compressed(f"{out}/earth.npz",land=land.astype(np.float16),lines=ln.astype(np.float16),lines110=ln2.astype(np.float16))
    best=None
    for H in (.3,.45,.6,.75,.9):
        for L0 in (4000.,7000.,12000.):
            s=np.mean([struct(cutland(noise(np.random.default_rng(k),H,L0),share)) for k in range(2)],0); e=np.abs(np.log(s/S)).mean()
            print("  H",H,"L0",L0,"mean log gap",round(e,3))
            if best is None or e<best[0]: best=(e,H,L0,s)
    e,H,L0,s=best; print("chosen H",H,"L0",L0,s.round(4)); T=(ln2*area).sum(); cells=200
    for c in (100,200,400,800,1600):
        l=invented(0,H,L0,share,c)[1]; q=(l*area).sum()/T; print("  borders of",c,"cells: line length over Earth's",round(q,2))
        if abs(np.log(q))<abs(np.log(globals().get("bq",1e9))): bq,cells=q,c
    for k in range(int(N)):
        land,l=invented(k,H,L0,share,cells); np.savez_compressed(f"{out}/w{k:02d}.npz",land=land.astype(np.float16),lines=l.astype(np.float16),lines110=l.astype(np.float16))
    print("cells",cells,"worlds",N)
