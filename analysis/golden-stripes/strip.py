"Dark red dots of the other panels against DUAL's brightest channel.   python -B analysis/golden-stripes/strip.py PICS.npz"
from common import *
def cc(a,b): return np.corrcoef(a.ravel()*1.,b.ravel()*1.)[0,1] if a.std() and b.std() else 0
def rows(a): return a-a.mean(1,keepdims=True)
V=D.max(2)
for n,y0,y1,x0,x1,mid in (("top right",1,364,387,768,1152),("strip",677,769,1,768,768),("bottom right",387,674,387,768,1152)):
    ys=np.arange(y0,y1,2); xs=np.arange(x0,x1,2); q=G[ys][:,xs]; r=np.abs(q-COL[1]).max(2)<=1; l=q.max(2)>24; t=l if n=="top right" else r
    for w,X in (("mirrored in the panel",mid-xs),("not mirrored",xs)):
        f=lambda d:(cc(t,V[ys+d][:,X]>=160),cc(rows(t*1.),rows((V[ys+d][:,X]>=160)*1.)),cc(t,D[ys+d][:,X,1]>=160)); a=f(0); z=np.array([f(d) for d in range(-ys[0],769-ys[-1]) if abs(d)>=10])
        print(n,"|",w,"| brightest>=160: likeness %.3f (best of %d slides %.3f), inside rows %.3f (%.3f) | green>=160: %.3f (%.3f)"%(a[0],len(z),z[:,0].max(),a[1],z[:,1].max(),a[2],z[:,2].max()))
    v=V[ys][:,mid-xs]; print("   share dotted by DUAL's brightest channel:"," ".join("%d:%.2f"%(k,t[(v>=k)&(v<k+8)].mean()) for k in range(96,250,8) if ((v>=k)&(v<k+8)).sum()>30))
