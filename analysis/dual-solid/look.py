"""Report only: where does the data's density differ from plain Remesh 8?  PYTHON -B look.py WORK OLDWORK DATA NAME PNG"""
from work import *; from score import load, body; from scipy.spatial import cKDTree; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W,O,data,name,png=sys.argv[1:6]; X=unit(tris(data) if os.path.isdir(data) else tris(W,data)); X=X[:body(X.mean(1),8)]; u=X.mean(1); V,T,S=load(f"{O}/{name}@smooth-8.npz"); Y=V[T]; c=Y.mean(1); z=np.load(f"{O}/{name}.npz"); e=z["V"][z["F"]]; nn=np.cross(e[:,2]-e[:,0],e[:,3]-e[:,1]); a=np.linalg.norm(nn,axis=1)/2*SIDE**2; nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12; sc=e.mean(1); t=cKDTree(sc)
d,i=t.query(u); N=np.abs(nn[i]); s=N.max(1); ax=N.argmax(1); g=np.where(s>.94,ax,np.where(N.min(1)<.34,3,4)); M=np.abs(nn); ga=np.where(M.max(1)>.94,M.argmax(1),np.where(M.min(1)<.34,3,4)); j=t.query(c)[1]; gc=ga[j]
print("direction of surface: across axis 1, 2, 3, edge-like, corner-like; triangles a square level, data",(np.bincount(g,minlength=5)/np.bincount(ga,a,minlength=5)).round(2),"plain",(np.bincount(gc,minlength=5)/np.bincount(ga,a,minlength=5)).round(2),"data/plain",(np.bincount(g,minlength=5)/np.bincount(gc,minlength=5)).round(3))
sg=nn[i,2]>0; print("   facing along axis 3: up / down, data/plain",[(((g==2)&(sg==q)).sum()/((gc==2)&((nn[j,2]>0)==q)).sum()).round(3) for q in (True,False)])
for x in range(3): h,b=np.histogram(u[:,x],16,(0,1)); k=np.histogram(c[:,x],16,(0,1))[0]; print("along axis",x+1,"data/plain in 16 slices",(h/np.maximum(k,1)).round(2)," n",h)
k=len(u)//40; o=[]; 
for r in range(40): w=box(u[r*k:(r+1)*k],3); q=np.unique(w); o.append(k/np.isin(box(c,3),q).sum())
print("along the list (40 parts), data / plain in the boxes they touch",np.round(o,2))
B=48; f,A=plt.subplots(1,3,figsize=(18,6))
for p,(x,y) in zip(A,((0,1),(0,2),(1,2))): h=np.histogram2d(u[:,x],u[:,y],B,((0,1),(0,1)))[0]; q=np.histogram2d(c[:,x],c[:,y],B,((0,1),(0,1)))[0]; im=p.imshow(np.where(q+h>40,h/np.maximum(q,1),np.nan).T,origin="lower",vmin=.2,vmax=1.4,cmap="viridis"); p.set_title(f"{name}: data / plain list, axes {x+1} {y+1}")
f.colorbar(im,ax=A); f.savefig(png,dpi=60)
