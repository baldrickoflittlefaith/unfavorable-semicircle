"""Picture: LOCUS beside real Blender output, by order, and folded into one small box. Usage: figure.py WORKDIR"""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=sys.argv[1]; c,s=CUBE["locus-piece"]; L=orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s
def bl(p): Z=np.load("%s/L1_%s.npz"%(W,p)); U=(Z["o:points on faces"]-Z["org"])/float(Z["side"]); return U+np.random.default_rng(1).normal(0,.3/s,U.shape)
fig,ax=plt.subplots(2,3,figsize=(12.5,9.2),facecolor="white",gridspec_kw={"hspace":.18,"wspace":.06})
for j,(U,t) in enumerate(((L,"LOCUS, one piece"),(bl("depth 7 SMOOTH"),"Blender: Remesh, 7 halvings"),(bl("depth 5 BLOCKS, depth 7 SMOOTH"),"Blender: Remesh twice, blocks first"))):
    N=len(U); g=np.random.default_rng(0).permutation(N)[:50000]; q=ax[0,j]; m=q.scatter(U[g,0],U[g,1],c=g/N,s=.6,cmap="viridis",vmin=0,vmax=1,linewidths=0,rasterized=True); q.set_title(t,fontsize=12); q.axhline(.5,color="#444",lw=.7); q.axvline(.5,color="#444",lw=.7)
    H=sum(np.histogram2d(U[:,a]*32%1,U[:,b]*32%1,24,((0,1),(0,1)))[0] for a,b in ((0,1),(1,2),(2,0))); H=H/H.mean(); q=ax[1,j]; h=q.imshow(H.T,origin="lower",extent=(0,1,0,1),cmap="Greys",vmin=0,vmax=3,interpolation="nearest")
    q.set_title("All its small boxes laid on top of each other",fontsize=10.5); 
for q in ax.ravel(): q.set_xlim(0,1); q.set_ylim(0,1); q.set_aspect("equal"); q.set_xticks([]); q.set_yticks([])
b=fig.colorbar(m,ax=ax[0],fraction=.015,pad=.01); b.set_ticks([0,1]); b.set_ticklabels(["first","last"]); b=fig.colorbar(h,ax=ax[1],fraction=.015,pad=.01); b.set_ticks([0,1,3]); b.set_ticklabels(["no points","even","3 times"])
fig.savefig("analysis/blender-real/locus-and-blender.png",dpi=110,bbox_inches="tight")
