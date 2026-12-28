"T9: mirror lines in LOCK's picture. Run from the project folder."
import numpy as np,sys
from scipy.ndimage import map_coordinates,gaussian_filter
a=np.fromfile("viewer/composites/one-offs/lock.rgb",np.uint8).reshape(-1,3).astype(float);print("frames",len(a));N=250;W=197.36
yy,xx=np.mgrid[0:N,0:N];i=np.clip(np.round(yy*W+(xx+.5)*W/N-.5).astype(int),0,len(a)-1);P=a[i]
def rings(p,cy,cx):
    r=np.hypot(yy-cy,xx-cx).astype(int);return p-(np.bincount(r.ravel(),p.ravel())/np.maximum(np.bincount(r.ravel()),1))[r]
c=(N-1)/2;ANG=np.arange(0,180,1.);r=np.hypot(yy-c,xx-c)<N/2-1
G=[]
for t in ANG:
    s=np.radians(2*t);dx,dy=xx-c,-(yy-c);X=np.cos(s)*dx+np.sin(s)*dy;Y=np.sin(s)*dx-np.cos(s)*dy;G.append(np.clip(np.round(c-Y),0,N-1).astype(int)*N+np.clip(np.round(c+X),0,N-1).astype(int))
def cor(u,v):u=u[r]-u[r].mean();v=v[r]-v[r].mean();return (u@v)/np.sqrt((u@u)*(v@v))
Q=[rings(P[...,k],c,c) for k in range(3)];n="RGB"
def scan(u,v):
    z=np.array([cor(u,v.ravel()[g]) for g in G]);return z
rng=np.random.default_rng(1)
print("plain likeness RG, RB, GB: %.3f %.3f %.3f"%(cor(Q[0],Q[1]),cor(Q[0],Q[2]),cor(Q[1],Q[2])))
def phase(u,ph):return np.fft.irfft2(np.fft.rfft2(u)*np.exp(1j*ph),(N,N))
res={}
for i,j in((0,2),(2,1),(0,1),(0,0),(1,1),(2,2)):
    z=scan(Q[i],Q[j]);k=int(z.argmax());M=[]
    for q in range(60):
        o=[rings(phase(P[...,m]-P[...,m].mean(),np.angle(np.fft.rfft2(rng.normal(size=(N,N))))),c,c) for m in {i,j}];o=o if len(o)>1 else o*2;zz=[cor(o[0],o[1].ravel()[g]) for g in G[::3]];M.append(max(zz))
    print("%s against mirrored %s: best %.3f at %d degrees (at 137: %.3f, at 47: %.3f); random phases, best angle: middle %.3f, highest of 60 %.3f"%(n[i],n[j],z[k],ANG[k],z[137],z[47],np.median(M),max(M)),flush=True)
print("with fine detail only (Gauss of 3 pixels taken off):",[(n[i]+n[j],round(float((z:=scan(Q[i]-gaussian_filter(Q[i],3),Q[j]-gaussian_filter(Q[j],3))).max()),3),int(ANG[z.argmax()])) for i,j in((0,2),(2,1),(0,1))])
for w in(20,30,45):
    d=np.degrees(np.arctan2(-(yy-c),xx-c))%360;R_=np.hypot(yy-c,xx-c);
    # rotational relation: is one channel another turned by an angle?
    pass
def polar(u):
    t=np.radians(np.arange(360));q=np.arange(10,120);return map_coordinates(u,[c-q[:,None]*np.sin(t),c+q[:,None]*np.cos(t)],order=1)
pl=[polar(q) for q in Q]
for i,j in((0,1),(0,2),(1,2)):
    z=[np.corrcoef(pl[i].ravel(),np.roll(pl[j],s,1).ravel())[0,1] for s in range(360)];k=int(np.argmax(z));print("%s against %s turned: best %.3f at %d degrees"%(n[i],n[j],z[k],k))
