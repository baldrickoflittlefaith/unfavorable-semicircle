"""Second route, step 2 (numpy and Pillow only; shares no code with the other programs): the whole score of the panel's red areas at the saved placings.
usage: python3 second_route.py   (from the project folder; reads europe-land.png and placings.json beside it)
europe-land.png: 1 = land, 0.05 degree a pixel, 45 W to 50 E, 76 N down to 20 N, from Natural Earth 1:50m (public domain), lakes as water."""
import json, numpy as np
from PIL import Image
A="analysis/golden-map/"; R=6371.; H,Wd=288,382; rad=np.pi/180
land=np.asarray(Image.open(A+"europe-land.png")).astype(bool)
px=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int)[386:674,386:768]
def blur(a,s):
    k=np.arange(-int(4*s+.5),int(4*s+.5)+1); g=np.exp(-k*k/(2*s*s)); g/=g.sum(); n=len(k)//2
    for ax in (0,1): a=np.apply_along_axis(lambda v: np.convolve(np.pad(v,n,mode="symmetric"),g,"valid"),ax,a)
    return a
def threshold(v,top):
    "the cut between two groups with the largest variance between them"
    e=np.linspace(0,top,257); h=np.histogram(v,e)[0]; c=(e[1:]+e[:-1])/2; best=(-1,0)
    for i in range(1,256):
        a,b=h[:i].sum(),h[i:].sum()
        if a and b: best=max(best,(a*b*((h[:i]*c[:i]).sum()/a-(h[i:]*c[i:]).sum()/b)**2,c[i-1]))
    return best[1]
r,g,b=px.transpose(2,0,1); red=(r>64)&(g<64)&(b<64); ok=np.ones((H,Wd)); ok[1::2,1::2]=0
d=np.sqrt(blur(red*ok,4)/blur(ok,4)); area=d>threshold(d,d.max()); wide=blur((g>64)*1.,8); use=~(wide>threshold(wide[wide>.01],wide.max()))
yy,xx=np.mgrid[:H,:Wd]; X=(xx+.5)/Wd-.5; Y=(H/2-yy-.5)/Wd
def look(lon,lat):
    i=np.floor((76-lat)/.05).astype(int); j=np.floor((lon+45)/.05).astype(int); inside=(i>=0)&(i<land.shape[0])&(j>=0)&(j<land.shape[1]); return np.where(inside,land[i.clip(0,land.shape[0]-1),j.clip(0,land.shape[1]-1)],False),inside
def vec(lon,lat): return np.array([np.cos(lat*rad)*np.cos(lon*rad),np.cos(lat*rad)*np.sin(lon*rad),np.sin(lat*rad)])
def flat(p):
    q=p["bend"]; x=X*(1+q[0])+Y*q[1]+q[2]*X**2+q[3]*X*Y+q[4]*Y**2; y=Y*(1-q[0])+q[5]*X**2+q[6]*X*Y+q[7]*Y**2; t=p["turn"]*rad; x,y=p["width_km"]*(x*np.cos(t)-y*np.sin(t)),p["width_km"]*(x*np.sin(t)+y*np.cos(t))
    # equal-area: Snyder's inverse formulas
    f=np.hypot(x,y); c=2*np.arcsin(f/2/R); s0,c0=np.sin(p["lat"]*rad),np.cos(p["lat"]*rad); return p["lon"]+np.arctan2(x*np.sin(c),f*c0*np.cos(c)-y*s0*np.sin(c))/rad,np.arcsin(np.cos(c)*s0+y*np.sin(c)*c0/f)/rad,np.zeros((H,Wd),bool)
def tilted(p):
    up=vec(p["lon"],p["lat"]); east=np.cross([0,0,1],up); east/=np.linalg.norm(east); north=np.cross(up,east); a,t,o=p["direction"]*rad,p["tilt"]*rad,p["turn"]*rad; w,h=p["width_km"],p["width_km"]*p["distance"]
    ahead,side=north*np.cos(a)+east*np.sin(a),east*np.cos(a)-north*np.sin(a); eye=h*(up*np.cos(t)-ahead*np.sin(t)); lift=ahead*np.cos(t)+up*np.sin(t)
    pt=w*((X*np.cos(o)-Y*np.sin(o))[...,None]*side+(X*np.sin(o)+Y*np.cos(o))[...,None]*lift); ray=pt-eye; ray/=np.linalg.norm(ray,axis=-1,keepdims=True)
    if p["surface"]=="table":
        s=-(eye@up)/(ray@up); g=eye+s[...,None]*ray; e,n=g@east,g@north; k=np.cos(p["lat"]*rad); m=np.log(np.tan(np.pi/4+p["lat"]*rad/2))+n/R/k; return p["lon"]+e/R/k/rad,(2*np.arctan(np.exp(m))-np.pi/2)/rad,s<0
    o3=eye+R*up; B=ray@o3; C=o3@o3-R*R; D=B*B-C; miss=(D<0)|(B>0); s=-B-np.sqrt(D.clip(0)); g=o3+s[...,None]*ray; return np.arctan2(g[...,1],g[...,0])/rad,np.arcsin((g[...,2]/R).clip(-1,1))/rad,miss
def score(p):
    lon,lat,miss=(tilted if p["view"]=="tilted" else flat)(p); L,inside=look(lon,lat); L=L&~miss
    # averages over cells of about 8 pixels, 48 x 36
    c=(yy*36//H)*48+(xx*48//Wd); n=np.bincount(c.ravel()); f=lambda v: np.bincount(c.ravel(),v.ravel()*1.)/n; T,l,u=f(area),f(L),f(use); u/=u.sum(); a,b=T-(T*u).sum(),l-(l*u).sum(); return (a*b*u).sum()/np.sqrt((a*a*u).sum()*(b*b*u).sum()),inside.mean()
for name,p in json.load(open(A+"placings.json")).items(): s,i=score(p); print(f"{name}: second route {s:.3f}, first route {p['first_route']:.3f}, difference {s-p['first_route']:+.3f}; cells inside the mask {i:.0%}")
