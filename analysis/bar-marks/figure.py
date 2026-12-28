"""Picture of the links between places 1 to 8 of a line.   PY -B analysis/bar-marks/figure.py  -> links.png"""
import json,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import SymLogNorm
D="analysis/bar-marks/"; ld=lambda f:[json.loads(l) for l in open(D+f) if l.startswith("{")]
P=[(p,z) for p in range(1,8) for z in range(p+1,9)]; R={r["kind"]:r["grid"] for r in ld("real.txt")}; M=ld("matched.txt"); own=lambda k,c:np.mean([r["grid"] for r in M if r["kind"]==k and r["crf"]==c],0)
plt.rcParams.update({"text.color":"#eee","axes.labelcolor":"#ddd","xtick.color":"#ccc","ytick.color":"#ccc","axes.edgecolor":"#555","font.size":11})
f,ax=plt.subplots(2,3,figsize=(12.5,8.8),facecolor="#0c0c0c",layout="constrained")
for r,row in enumerate(((("⊕BROTHER, fine compression",R["brother"]),("⊕BELT",R["belt"]),("Own video, marks in random order,\ncompressed like ⊕BELT",own("belt",23))),(("⊕BROTHER, compressed again\nlike ⊕RATE",R["brother compressed as rate"]),("⊕RATE",R["rate"]),("Own video, marks in random order,\ncompressed like ⊕RATE",own("rate",25))))):
    for c,(t,g) in enumerate(row):
        A=np.full((7,7),np.nan); x=ax[r,c]; x.set_facecolor("#0c0c0c")
        for (p,z),v in zip(P,g): A[p-1,z-2]=v; x.text(z-2,p-1,f"{v:.0f}" if abs(v)>=9.5 else f"{max(v,0) if v>-.05 else v:.1f}",ha="center",va="center",fontsize=9,color="#0c0c0c" if v>25 else "#eee")
        im=x.imshow(A,cmap="viridis",norm=SymLogNorm(1,vmin=0,vmax=350)); x.set_xticks(range(7),range(3,10)); x.set_yticks(range(7),range(2,9)); x.set_title(t,fontsize=11)
        if r: x.set_xlabel("mark, counted from the left")
        if not c: x.set_ylabel("mark")
b=f.colorbar(im,ax=ax,shrink=.7,ticks=[0,1,10,100,300]); b.ax.set_yticklabels(["0","1","10","100","300"]); b.set_label("strength of the link (0 = none)"); f.get_layout_engine().set(h_pad=.12); f.savefig(D+"links.png",dpi=100,facecolor="#0c0c0c")
