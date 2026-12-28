"""Addition F: how LOCK is mixed with its quarter turn; and a look at RAPID and the diagonal   -> lockmix.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed","analysis/turned"]
import numpy as np, pictures; from scipy.ndimage import gaussian_filter as G
A=pictures.pictures()
def orb(n): 
    "label of the orbit of every pixel"
    i=np.arange(n*n).reshape(n,n); return np.minimum.reduce([np.rot90(i,k) for k in range(4)])
def surround(b): ok=np.isfinite(b).astype(float); f=np.nan_to_num(b); w=G(np.pad([[1.]],20),4).max(); return (G(f,4)-w*f)/np.maximum(G(ok,4)-w*ok,1e-3)
def slope(x,c): c0=c-c.mean(); s=(c0*(x-x.mean())).sum()/(c0**2).sum(); e=x-x.mean()-s*c0; return s,(e.var()/(c0**2).sum())**.5
for n in ("LOCK","RELOCK"):
    a=A[n].astype(float); L=orb(250); r=np.random.default_rng(1).random(250*250); half=r[L]<.5; print(n)
    for part,h in (("A",half),("B",~half)):
        for t in (1,2,3):
            o=[]
            for i in range(3):
                x=a[...,i]; c=np.rot90(x,t); m=h&np.isfinite(x)&np.isfinite(c)&(surround(x)<8)&(surround(c)>40); s,e=slope(x[m],c[m]); o.append("%.3f+-%.3f (%d)"%(s,e,m.sum()))
            print("  ",part,"turn",t,"dark surroundings, turned one bright: slope R G B",*o)
    x=a.max(2)
    for t in (1,3):
        c=np.rot90(x,t); m=np.isfinite(x)&np.isfinite(c)&(surround(x)<8); q=[0,5,15,30,60,100,150,256]; print("   turn",t,"mean of X in dark surroundings by value of the turned pixel",[(q[j],round(float(x[m&(c>=q[j])&(c<q[j+1])].mean()),2),int((m&(c>=q[j])&(c<q[j+1])).sum())) for j in range(7)])
x=A["RAPID"].astype(float).max(2); z=x-G(x,4); print("RAPID and its mirror image at the diagonals, moves -3 to 3 (rows, across): turn 1 mirrored / turn 3 mirrored")
for q in (1,3):
    t=np.rot90(z[:,::-1],q); print(np.array([[round(np.corrcoef(z.ravel(),np.roll(t,(i,j),(0,1)).ravel())[0,1],3) for j in range(-3,4)] for i in range(-3,4)]))
