"""Separate check of two results. python3 -B analysis/mnat-repo/pictures/coordinator_check.py  (needs numpy)
1. BROTHER: at every place, are the 5 x 5 surroundings equal to those 256 rows and 256 columns away? Draws no conclusion from single dots.
2. HARVEST, rows 630 to 699: blue of the rows before and after row 675 at the same red and green, by averaging 15 pixels."""
import numpy as np
O="viewer/composites/one-offs/"
from PIL import Image; b=np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(float)[::2,::2]; n=len(b); print("BROTHER",n,"(the file shows each pixel as 2 x 2)")
def box(a,k): 
    c=np.cumsum(np.cumsum(np.pad(a,((1,0),(1,0))),0),1); return c[k:,k:]-c[:-k,k:]-c[k:,:-k]+c[:-k,:-k]
def like(dy,dx,k=21):
    g=b.mean(2); h=np.roll(g,(dy,dx),(0,1)); N=k*k; mg,mh=box(g,k)/N,box(h,k)/N
    return (box(g*h,k)/N-mg*mh)/np.sqrt((box(g*g,k)/N-mg**2)*(box(h*h,k)/N-mh**2)+1e-9)
m=like(256,256); print("share of places with likeness above 0.5 in windows of 21: at 256,256: %.3f"%(m>.5).mean())
rng=np.random.default_rng(1); o=[(like(int(y),int(x))>.5).mean() for y,x in rng.integers(20,n-20,(60,2))]; print("  60 other moves: at most %.3f"%max(o))
ys,xs=np.nonzero(m>.5); ys=ys+10; xs=xs+10
for q in ((0,0),(0,1),(1,0),(1,1)):
    s=(ys//256==q[0])&(xs//256==q[1])
    if s.sum(): u=ys[s]+xs[s]; v=ys[s]-xs[s]; print("  quarter",q,"places",int(s.sum()),"middle row %.0f column %.0f; row+column spans %d, row-column spans %d"%(ys[s].mean(),xs[s].mean(),np.ptp(np.percentile(u,[1,99])),np.ptp(np.percentile(v,[1,99]))))
h=np.fromfile(O+"harvest.rgb",np.uint8).reshape(700,750,3).astype(float)[:,np.arange(750)%15!=8][630:]
p=h[:,:690].reshape(70,46,15,3).mean(2)
up,lo=p[45:].reshape(-1,3),p[:45].reshape(-1,3); d=[]
for x in up:
    k=np.hypot(*(lo[:,:2]-x[:2]).T)<4
    if k.any(): d.append(x[2]-lo[k,2].mean())
d=np.array(d); print("HARVEST: blue of rows 675 on, minus earlier rows at the same red and green (within 4 levels): %d places, middle %.2f, above zero in %.0f%%"%(len(d),np.median(d),100*(d>0).mean()))
e=[]
for x in lo[::3]:
    k=(np.hypot(*(lo[:,:2]-x[:2]).T)<4)&(np.abs(lo-x).sum(1)>0)
    if k.any(): e.append(x[2]-lo[k,2].mean())
print("  the same among the earlier rows: middle %.2f, spread %.2f"%(np.median(e),np.std(e)))
