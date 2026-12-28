"FOND's halves in 3D: straight rays from the black corner?   nice python -B analysis/woven-halves/rays.py halves.npz OUTDIR"
import numpy as np, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter
R=np.random.default_rng(4); h=np.load(sys.argv[1]); O=sys.argv[2]; A,B=h["A"][30:220],h["B"][30:220]
def off(g):   # g: groups x points x 3. median distance to the ray through black along the group's middle hue, over median distance to the group's middle colour
    g=np.where(g<=2,0,g); hue=np.median(g/np.maximum(g.max(2,keepdims=True),1),1); hue/=np.maximum(np.linalg.norm(hue,axis=1,keepdims=True),1e-6)
    a=(g*hue[:,None]).sum(2); return np.median(np.linalg.norm(g-a[...,None]*hue[:,None],axis=2)),np.median(np.linalg.norm(g-np.median(g,1,keepdims=True),axis=2))
def sh(g): return np.stack([R.permuted(g[...,i],axis=1) for i in range(3)],2)
for n,g in (("bands, a ray for each row",A),("bands, a ray for each column",A.transpose(1,0,2)),("lines, a ray for each column",B.transpose(1,0,2)),("lines, a ray for each row",B)):
    a,b=off(g); S=np.array([off(sh(g))[0] for _ in range(100)]); print("%-30s distance to the ray %.1f, to the middle colour %.1f | shuffled inside the group: to the ray %.1f (lowest %.1f) | real over shuffled %.2f"%(n,a,b,S.mean(),S.min(),a/S.mean()))
r2=lambda y,f:1-((y-f)**2).mean()/y.var()
print("brightness (brightest channel): foretold by the 8 pixels around, by its row, by its column; luck near 0 or below")
for n,g in (("bands",A),("lines",B)): v=g.max(2); print("  %s: %.2f %.2f %.2f"%(n,r2(v,(uniform_filter(v,3)*9-v)/8),r2(v,(v.sum(1,keepdims=True)-v)/(v.shape[1]-1)),r2(v,(v.sum(0,keepdims=True)-v)/(len(v)-1))))
fig=plt.figure(figsize=(13,6.6),facecolor="#111")
for i,(g,t) in enumerate(((A,"The bands: a wide cloud"),(B,"The lines: rays from the black corner, one per column"))):
    p=g.reshape(-1,3); ax=fig.add_subplot(1,2,i+1,projection="3d",facecolor="#111"); ax.scatter(p[:,0],p[:,2],p[:,1],c=np.clip(p/255*.85+.15,0,1),s=1.6,alpha=.7,linewidths=0); ax.view_init(18,-58); ax.set_box_aspect((1,1,1),zoom=.93); ax.set_title(t,color="w")
    for a,l in ((ax.set_xlabel,"red"),(ax.set_ylabel,"blue"),(ax.set_zlabel,"green")): a(l,color="w")
    ax.set_xlim(0,255); ax.set_ylim(0,255); ax.set_zlim(0,255); ax.tick_params(colors="#999",labelsize=7)
    for a in (ax.xaxis,ax.yaxis,ax.zaxis): a.set_pane_color((.12,.12,.12,1))
fig.subplots_adjust(0,.02,1,.93,0); fig.savefig(O+"/fig-fond-3d.png",dpi=95,facecolor="#111")
