"HARVEST, top left panel: exact fit of the turned copy, fitted on one half and scored on the other; draws both copies. Run from the project folder."
import sys;sys.path.insert(0,__file__.rpartition("/")[0])
from turned import *
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize
P1,P2=panel();a=P1.mean(2);dark=(P1.max(2)<16).astype(float);b=P2.mean(2)
A=gaussian_filter(a,1);w=gaussian_filter(dark,1);B=gaussian_filter(b*dark,1)/np.maximum(w,1e-3);M=(dark>0)&(w>.3)
yy,xx=np.nonzero(M);v=B[M]
def cells(p,y,x):
    "place in the first picture that belongs to a place of the second; p = angle, size down, size across, place in the first picture of the middle of the second"
    t=np.deg2rad(p[0]);c,s=np.cos(t),np.sin(t);y=y-79.;x=x-93.
    return (c*y-s*x)/p[1]+p[3],(s*y+c*x)/p[2]+p[4]
def score(p,k,least=600):
    r,q=cells(p,yy[k],xx[k]);m=(r>=0)&(r<=158)&(q>=0)&(q<=186)
    return np.corrcoef(map_coordinates(A,[r[m],q[m]],order=1),v[k][m])[0,1] if m.sum()>least else -1
def fit(k,start):
    best=max(((score(q,k),tuple(q)) for d in (-2,0,2) for dy in range(-8,9,4) for dx in range(-8,9,4) for q in [np.array(start)+[d,0,0,dy,dx]]))
    r=minimize(lambda q:-score(q,k)+10*max(0,abs(q[1]-1)-.15)+10*max(0,abs(q[2]-1)-.15),best[1],method="Nelder-Mead",options=dict(initial_simplex=np.array([best[1]]+[np.array(best[1])+d for d in np.diag([1.5,.03,.03,2,2])]),maxiter=600));return r.x
def place(k,ang):
    m=np.zeros(M.shape);m[yy[k],xx[k]]=1;r,dy,dx,n=ncc(*turned(A,ang),B,m,.35*m.sum())
    # middle of the second picture (79,93) expressed in the first
    t=np.deg2rad(ang);y,x=79-dy-149.5,93-dx-149.5
    return r,[ang,1,1,np.cos(t)*y-np.sin(t)*x+79,np.sin(t)*y+np.cos(t)*x+93]
half={"left":xx<94,"right":xx>=94};every=np.ones(len(xx),bool)
for u,o in (("left","right"),("right","left")):
    s=place(half[u],19)[1];p=fit(half[u],s);print("fitted on the",u,"half from 19 degrees: %.3f"%score(p,half[u]),np.round(p,3),"score on the",o,"half: %.3f"%score(p,half[o]))
    rest=[]
    for d in range(-180,180,5):
        if abs(d-19)<=6:continue
        r,q=place(half[u],d);rest.append((round(score(q,half[o]),3),d))
    print("   other angles, scored on the",o,"half:",sorted(rest,reverse=True)[:5])
p=fit(every,place(every,19)[1]);print("whole panel: %.3f"%score(p,every),"angle %.2f, size %.3f down %.3f across, middle at %.1f %.1f"%tuple(p))
np.save(sys.argv[1]+"/turn.npy",p)
Y,X=np.mgrid[:159,:187];r,q=cells(p,Y,X);inside=(r>=0)&(r<=158)&(q>=0)&(q<=186)
T=np.where(inside,map_coordinates(a,[r,q],order=1,cval=0),0)
lit=lambda z:z>40
near=lambda z:gaussian_filter(lit(z).astype(float),1.2)
m=inside&(dark>0)
print("where the first picture is black and the turned copy is known: %d places; second lit there at %.2f where the turned copy is lit, at %.2f where it is black"%(m.sum(),lit(b)[m&lit(T)].mean(),lit(b)[m&(near(T)<.02)].mean()))
print("likeness of the second picture with: the first %.3f, the brighter of the first and its turned copy %.3f"%(np.corrcoef(gaussian_filter(b,1)[inside],gaussian_filter(a,1)[inside])[0,1],np.corrcoef(gaussian_filter(b,1)[inside],gaussian_filter(np.maximum(a,T),1)[inside])[0,1]))
# levels where both are lit etc.
from PIL import Image,ImageDraw
def im(z,k=3): return Image.fromarray(np.clip(z,0,255).astype(np.uint8)).resize((z.shape[1]*k,z.shape[0]*k),0)
only=np.where(dark[...,None]>0,P2,0)                       # second picture where the first is black
# turned back: for every place of a larger sheet around the first picture, the place in the second
pad=70;Yb,Xb=np.mgrid[-pad:159+pad,-pad:187+pad];t=np.deg2rad(p[0]);c,s=np.cos(t),np.sin(t);u=(Yb-p[3])*p[1];w_=(Xb-p[4])*p[2]
ry,rx=c*u+s*w_+79,-s*u+c*w_+93
def fill(z,mask,sg):n=gaussian_filter(mask.astype(float),sg);return gaussian_filter(z*mask,sg)/np.maximum(n,.05)
F=np.stack([fill(P2[...,i],dark,.8) for i in range(3)],2)
back=np.stack([map_coordinates(F[...,i],[ry,rx],order=1,cval=0) for i in range(3)],2)
np.savez(sys.argv[1]+"/turn.npz",back=back,only=only,P1=P1,P2=P2,T=T,ry=ry,rx=rx,pad=pad)
im(back,3).save(sys.argv[1]+"/back.png");im(P1,3).save(sys.argv[1]+"/first.png");im(P2,3).save(sys.argv[1]+"/second.png");im(only,3).save(sys.argv[1]+"/only.png")
