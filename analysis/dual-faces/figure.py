"""PYTHON -B figure.py WORK OLDWORK -> fend-remesh.png"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from place import groups, BOX
W,O=sys.argv[1:3]; BG="#0c0c0c"; plt.rcParams.update({"font.family":"DejaVu Sans","text.color":"#e8e8e8","axes.labelcolor":"#c8c8c8","xtick.color":"#9a9a9a","ytick.color":"#9a9a9a","axes.edgecolor":"#444444","font.size":21})
m=groups(W,"fend").mean(1); z=np.load(O+"/sheet-8-SMOOTH.npz"); x=z["V"][z["F"]].mean(1); c3=np.load(O+"/chart3.npy"); n=289722; c=np.array(BOX["fend"][0]); oc=lambda p:((p>c)*[4,2,1]).sum(1)
f=plt.figure(figsize=(15,11),facecolor=BG); g=f.add_gridspec(2,3,height_ratios=[1.5,1],hspace=.3,wspace=.05,left=.1,right=.99,top=.92,bottom=.09)
a=f.add_subplot(g[0,0]); a.imshow(c3[...,2],cmap="gray",vmin=20,vmax=175,extent=(0,255,255,0),interpolation="nearest"); a.set_title("Chart 3: the input\n100 × 100 points",fontsize=22)
r=np.random.default_rng(0)
for k,(p,t) in enumerate(((x[:n],"Calculated in Blender\nfirst 289,722 squares"),(m,"Sent in FEND\n303,929 squares"))):
    b=f.add_subplot(g[0,k+1]); i=np.sort(r.permutation(len(p))[:90000]); s=b.scatter(p[i,0],p[i,1],c=i/len(p),s=.8,cmap="viridis",lw=0,rasterized=True); b.set_xlim(0,255); b.set_ylim(255,0); b.set_aspect("equal"); b.set_title(t,fontsize=22); b.set_facecolor(BG); b.set_yticks([]); b.set_xticks([0,100,200])
    if k==1: q=b.inset_axes([.58,.13,.34,.035]); h=f.colorbar(s,cax=q,orientation="horizontal"); h.set_ticks([0,1]); h.set_ticklabels(["first","last"]); q.set_title("place in the list",fontsize=17); q.tick_params(labelsize=17)
a.set_facecolor(BG); a.set_xticks([0,100,200]); a.set_yticks([0,100,200]); d=f.add_subplot(g[1,:]); d.set_facecolor(BG); A=np.bincount(oc(x),minlength=8)[:5]; B=np.bincount(oc(m),minlength=8)[:5]; u=np.arange(5)
for o,v,col,l in ((-.2,A,"#3987e5","Calculated"),(.2,B,"#d95926","FEND")):
    d.bar(u+o,v,.37,color=col,label=l); [d.text(i+o,y+1500,f"{y:,}",ha="center",fontsize=18) for i,y in enumerate(v)]
d.set_xticks(u,["left, top,\ndark","left, top,\nlight","left, bottom,\ndark","left, bottom,\nlight","right, top,\ndark"]); d.set_ylim(0,128000); d.set_yticks([0,50000,100000],["0","50,000","100,000"]); d.legend(frameon=False,loc="upper right",ncols=2); d.set_title("Squares in each of the five boxes that FEND completes",fontsize=22); [d.spines[s].set_visible(False) for s in ("top","right")]
f.savefig("analysis/dual-faces/fend-remesh.png",dpi=110,facecolor=BG)
