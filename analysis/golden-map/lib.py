"Placing a panel on a globe: projections, scoring, refinement (torch). Panel cells are measured in km from the panel's centre, x right, y up."
import math, numpy as np, torch
import torch.nn.functional as F
dev="cuda"; R=6371.; PANEL_W=382; pi=math.pi
def cells(px,h=288,w=382):
    "centres of square cells of px pixels, in units of the panel's width, and the block averager"
    ny,nx=round(h/px),round(w/px); X=((torch.arange(nx)+.5)/nx-.5); Y=-((torch.arange(ny)+.5)/ny-.5)*h/w
    return X.repeat(ny,1).flatten().to(dev),Y[:,None].repeat(1,nx).flatten().to(dev),ny,nx
def down(a,ny,nx): return F.interpolate(torch.as_tensor(a,dtype=torch.float32)[None,None],size=(ny,nx),mode="area")[0,0].flatten().to(dev)
def place(proj,lon,lat,x,y):
    """lon, lat (radians) of the panel's centre, shape [n,1]; x, y km at the centre's scale, shape [n,cells]. Returns lon, lat of the cells, nan outside."""
    s,c=torch.sin(lat),torch.cos(lat)
    if proj in ("equal-area","orthographic"):
        rho=torch.hypot(x,y).clamp(min=1e-6); q=rho/(2*R) if proj=="equal-area" else rho/R; bad=q>=1; q=q.clamp(max=1); a=2*torch.asin(q) if proj=="equal-area" else torch.asin(q)
        ca,sa=torch.cos(a),torch.sin(a); u,v=x/rho,y/rho; la=torch.asin((ca*s+sa*v*c).clamp(-1,1)); lo=lon+torch.atan2(sa*u,ca*c-sa*v*s)
    elif proj=="plate": la=lat+y/R; lo=lon+x/R; bad=la.abs()>pi/2
    elif proj=="mercator": la=torch.atan(torch.sinh(torch.asinh(s/c)+y/R/c)); lo=lon+x/R/c; bad=la.abs()>1.48
    elif proj=="conic":
        n=torch.where(s.abs()<.17,.17*torch.sign(s+1e-9),s); la0=torch.asin(n); r0=R*torch.cos(la0)/n; g=torch.sign(n)
        xx,yy=x*g,(r0-y)*g; rho=torch.hypot(xx,yy).clamp(min=1e-3); th=torch.atan2(xx,yy)/n
        t0=torch.tan(pi/4+la0/2); la=2*torch.atan((r0.abs()/rho)**(1/n)*t0)-pi/2; lo=lon+th; bad=(th.abs()>pi)|~torch.isfinite(la)
        la=la.nan_to_num(0)
    elif proj in ("polar N","polar S"):
        g=1. if proj=="polar N" else -1.; d=(pi/2-g*lat).clamp(1e-3,2.8); k=1/torch.cos(d/2)**2; r=2*R*torch.tan(d/2)
        # local axes on the plane: up = towards north
        ex,ey=torch.cos(lon),g*torch.sin(lon); nx,ny=-torch.sin(lon),g*torch.cos(lon)   # east, north on the plane (x=r sin lon, y=-g r cos lon)
        px=r*torch.sin(lon)+k*(x*ex+y*nx*g*g if g>0 else x*ex-y*nx); py=-g*r*torch.cos(lon)+k*(x*ey+y*ny if g>0 else x*ey-y*ny)
        la=g*(pi/2-2*torch.atan(torch.hypot(px,py)/(2*R))); lo=torch.atan2(px,-g*py); bad=torch.zeros_like(la,dtype=torch.bool)
    return lo,la,bad
class World:
    def __init__(s,f):
        z=np.load(f); s.r={k:torch.as_tensor(z[k].astype(np.float32)).to(dev) for k in ("land","lines","lines110")}; s.h,s.w=s.r["land"].shape; s.c={}
    def blur(s,cell,wide):
        "both layers averaged over about one cell (Gaussian of 0.45 cells), the same in km everywhere"
        key=round(math.log(cell)*50)
        if key in s.c: return s.c[key]
        o=[]
        for a in (s.r["land"],s.r["lines110" if wide>3000 else "lines"]):
            sg=.45*cell/R; dl=pi/s.h; k=int(3*sg/dl)+1; g=torch.exp(-.5*(torch.arange(-k,k+1,device=dev)*dl/sg)**2); g/=g.sum()
            b=F.conv2d(F.pad(a[None,None],(0,0,k,k),mode="replicate"),g[None,None,:,None])[0,0]
            la=(pi/2-(torch.arange(s.h,device=dev)+.5)*dl); f=torch.arange(s.w//2+1,device=dev)[None]; q=torch.exp(-.5*(f*sg/torch.cos(la)[:,None].clamp(min=1e-3))**2)
            o.append(torch.fft.irfft(torch.fft.rfft(b,dim=1)*q,n=s.w,dim=1))
        m=torch.stack(o)[None]; m=torch.cat([m[...,-2:],m,m[...,:2]],-1)
        if len(s.c)>6: s.c.clear()
        s.c[key]=m; return m
    def sample(s,m,lo,la,bad):
        gx=((lo/(2*pi)+.5)%1)*s.w+2; gy=(.5-la/pi)*s.h; grid=torch.stack([gx/(s.w+4)*2-1,gy/s.h*2-1],-1)
        return F.grid_sample(m,grid[None],mode="bilinear",padding_mode="border",align_corners=False)[0]*~bad      # [2,n,cells]
def turn(x,y,a): return x*torch.cos(a)-y*torch.sin(a),x*torch.sin(a)+y*torch.cos(a)
def bend(x,y,b):
    "b [n,8]: stretch, shear, then six terms of quadratic bending; x, y in panel widths"
    b=b[:,:,None]; q=(x*x,x*y,y*y); return x*(1+b[:,0])+y*b[:,1]+sum(b[:,2+k]*q[k] for k in range(3)),y*(1-b[:,0])+x*b[:,1]*0+sum(b[:,5+k]*q[k] for k in range(3))
def corr(L,T,Wt):
    "weighted correlation of each row of L [n,cells] with T [cells] or [n,cells]"
    q=Wt/Wt.sum(-1,keepdim=True); ml=(L*q).sum(-1,keepdim=True); mt=(T*q).sum(-1,keepdim=True); a,b=L-ml,T-mt
    return (a*b*q).sum(-1)/((a*a*q).sum(-1)*(b*b*q).sum(-1)).clamp(min=1e-8).sqrt(),ml[:,0],(a*a*q).sum(-1)
HALVES=("all","left","right","upper","lower","q1","q2","q3","q4")
def weights(ny,nx):
    y,x=torch.meshgrid(torch.arange(ny),torch.arange(nx),indexing="ij"); l,u=x<nx/2,y<ny/2
    return [m.float().flatten().to(dev) for m in (l|True,l,~l,u,~u,l&u,~l&u,l&~u,~l&~u)]
def km(lo1,la1,lo2,la2): return R*np.arccos(np.clip(np.sin(la1)*np.sin(la2)+np.cos(la1)*np.cos(la2)*np.cos(lo1-lo2),-1,1))
