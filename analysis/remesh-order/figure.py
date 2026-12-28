"""The figure.  nice PYTHON -B analysis/remesh-order/figure.py WORK"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, fit, rule
W=sys.argv[1]; plt.rcParams.update({"figure.facecolor":"#0c0c0c","axes.facecolor":"#0c0c0c","savefig.facecolor":"#0c0c0c","text.color":"#d8d8d8","axes.labelcolor":"#d8d8d8","xtick.color":"#a8a8a8","ytick.color":"#a8a8a8","axes.edgecolor":"#444444","font.size":11})
R=rule.remesh(7).reshape(-1); T=R.max()+1; fig,ax=plt.subplots(1,3,figsize=(15,5.6),gridspec_kw={"width_ratios":[1.15,1,1]})
m=fit.put(fit.load(W,"locus").mean(1),np.load(W+"/locus-7-remesh.npz")["p"],7); i=np.arange(0,len(m),9)
def near(R,m):
    G=[np.round(m-.5*np.eye(3)[d]).astype(int).clip(0,127) for d in range(3)]; d=np.argmin([((m-G[a]-.5*np.eye(3)[a])**2).sum(1) for a in range(3)],0); g=np.array(G)[d,np.arange(len(m))]; return R[d,g[:,0],g[:,1],g[:,2]]
for r,c,l in (("sweep","#e08a4a","rows, x then y then z"),("remesh","#5aa9e6","Remesh's order")): ax[0].plot(i/1000,near(rule.rule(r,7),m[i])/T*100,".",ms=1.1,color=c,label=l,rasterized=True)
ax[0].set(xlabel="place in LOCUS's list, thousands",ylabel="place in the whole order, percent",title="Where each square of LOCUS falls"); g=ax[0].legend(markerscale=12,facecolor="#0c0c0c",edgecolor="#444444",loc="upper left")
A=[("Remesh's order",.9850),("planes in\nanother order",.8357),("boxes only,\nno planes last",.4634),("shuffled in\nruns of 64",.4165),("chunks of 16",.1047),("rows",.0563),("one axis\nat a time",.0447),("shuffled",.0065)]
b=ax[1].barh([a for a,_ in A][::-1],[v*100 for _,v in A][::-1],color=["#777777"]*7+["#5aa9e6"]); [ax[1].text(v*100+1.5,k,"%.1f"%(v*100),va="center",fontsize=10) for k,(a,v) in enumerate(A[::-1])]; ax[1].set(xlim=(0,115),xlabel="squares that fit the order, percent",title="A. The order fits")
import re; Y={}
for l in open("analysis/remesh-order/corners.txt"):
    g=re.match(r"(\S+) +axis.*list \[(.*?)\]",l)
    if g: Y.setdefault(g[1],[]).append([float(v) for v in g[2].split()])
x=np.arange(8); ax[2].bar(x-.2,np.mean(Y["locus"],0)*100,.38,color="#5aa9e6",label="LOCUS"); ax[2].bar(x+.2,np.mean(Y["v-coral-SMOOTH"],0)*100,.38,color="#c9c9c9",label="Blender test object")
ax[2].set_xticks(x,["1\nallowed","2","3","4","5\nallowed","6","7","8"]); ax[2].set(ylim=(0,55),xlabel="the eight ways to list the corners of a square",ylabel="squares, percent",title="C. The corners fit"); ax[2].legend(facecolor="#0c0c0c",edgecolor="#444444",loc="upper center")
[a.spines[["top","right"]].set_visible(False) for a in ax]; fig.tight_layout(w_pad=2.5); fig.savefig("analysis/remesh-order/remesh-order.png",dpi=110)
