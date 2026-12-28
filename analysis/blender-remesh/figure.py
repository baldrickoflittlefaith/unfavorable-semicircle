"""Picture: when the points of the last few percent come out. Corners against faces of a test shape, and LOCUS."""
import sys; sys.path[:0]=["analysis/blender-remesh","analysis/point-order"]
from score import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f=R.head; V,F,_=R.remesh(f,7,"smooth",box=R.bounds(f)); G=R.onfaces(V,F,262050); c,s=CUBE["locus-piece"]; L=orient((load("locus-piece")@frame("locus-piece").T-(np.array(c)-s/2))/s,*WAY["locus-piece"])-.58/s
fig,ax=plt.subplots(2,3,figsize=(12.5,8.8),facecolor="white",gridspec_kw={"hspace":.16,"wspace":.06}); cm=plt.get_cmap("viridis")
for j,(U,t) in enumerate(((V,"Test shape: Remesh corners"),(G,"Test shape: points on Remesh faces"),(L,"LOCUS, one piece"))):
    N=len(U); t0=int(N*.969); g=np.random.default_rng(0).permutation(N)[:50000]; q=ax[0,j]; m=q.scatter(U[g,0],U[g,1],c=g/N,s=.6,cmap=cm,vmin=0,vmax=1,linewidths=0,rasterized=True); q.set_title(t,fontsize=12); q=ax[1,j]; T=U[t0:]; q.scatter(T[:,0],T[:,1],s=1.3,color="#b3261e",linewidths=0,rasterized=True); q.set_title("Only its last 3.1%",fontsize=11)
for q in ax.ravel():
    for v in (.5,): q.axhline(v,color="#444",lw=.7); q.axvline(v,color="#444",lw=.7)
    q.set_xlim(0,1); q.set_ylim(0,1); q.set_aspect("equal"); q.set_xticks([]); q.set_yticks([])
b=fig.colorbar(m,ax=ax,orientation="horizontal",fraction=.03,pad=.04,aspect=50); b.set_ticks([0,1]); b.set_ticklabels(["first","last"]); fig.savefig("analysis/blender-remesh/corners-faces-locus.png",dpi=110,bbox_inches="tight")
