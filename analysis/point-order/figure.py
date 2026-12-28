"""The best picture: LOCUS and DUAL seen flat, first 97-99% and the tail, coloured by when each point is posted."""
import sys; sys.path.insert(0,"analysis/point-order")
from faces import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(2,3,figsize=(13.5,9.4),facecolor="white",gridspec_kw={"hspace":.12}); cm=plt.get_cmap("viridis")
for r,(n,t0,nm2) in enumerate((("locus-piece",253950,"LOCUS, one piece"),("dual",585900,"DUAL"))):
    c,s=CUBE[n]; U=orient((load(n)@frame(n).T-(np.array(c)-s/2))/s,*WAY[n]); N=len(U); t=np.arange(N)/N; g=np.random.default_rng(0).permutation(t0)[:60000]
    for a,(x,y,lab) in enumerate(((0,1,"first and second direction"),(0,2,"first and third direction"))):
        q=ax[r,a]; m=q.scatter(U[g,x],U[g,y],c=t[g],s=.6,cmap=cm,vmin=0,vmax=1,linewidths=0,rasterized=True); q.set_title("%s: %s"%(nm2,lab),fontsize=11)
        for v,w in ((.5,1.4),(.25,.6),(.75,.6)): q.axhline(v,color="#444",lw=w); q.axvline(v,color="#444",lw=w)
    q=ax[r,2]; T=U[t0:]; q.scatter(T[:,0],T[:,1],s=1.2,color="#b3261e",linewidths=0); q.set_title("Only the last %s points"%format(N-t0,","),fontsize=11)
    for v in (.5,): q.axhline(v,color="#444",lw=.6); q.axvline(v,color="#444",lw=.6)
for q in ax.ravel(): q.set_xlim(0,1); q.set_ylim(0,1); q.set_aspect("equal"); q.set_xticks([]); q.set_yticks([])
b=fig.colorbar(m,ax=ax,orientation="horizontal",fraction=.03,pad=.03,aspect=50); b.set_ticks([0,1]); b.set_ticklabels(["posted first","posted last"]); fig.savefig("analysis/point-order/order-cube.png",dpi=110,bbox_inches="tight")
