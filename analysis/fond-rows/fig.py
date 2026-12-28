"Figures.   python -B analysis/fond-rows/fig.py PICS.npz WORKDIR OUTDIR"
import sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from base import *
F,m,n,h,B=load(sys.argv[1]); own=~B&(m>40); Z=np.load(sys.argv[2]+"/marks.npz"); O=sys.argv[3]; lab=Z["lab"]
q=[(np.sum(lab==lab[y,x]),y,x) for y,x in Z["first"] if y>=40 and not A[x]]; q=sorted(sorted(q,reverse=True)[:8],key=lambda a:a[1])
fig,ax=plt.subplots(2,4,figsize=(12,6.8),facecolor="white")
for a,(_,y,x) in zip(ax.flat,q):
    xs=np.where(lab==lab[y,x])[1]; c=int(np.clip((xs.min()+xs.max())//2,8,191)); g=n[y-3:y+12,c-8:c+9]
    a.imshow(g,extent=(c-8.5,c+8.5,y-3-.5+len(g),y-3.5),interpolation="nearest",aspect="equal"); a.set_title("starts in row %d"%y,fontsize=11); a.set_xlabel("column",fontsize=9); a.set_ylabel("row",fontsize=9); a.tick_params(labelsize=8)
fig.suptitle("The eight largest marks in the lines' columns, brightness evened out",fontsize=13); fig.tight_layout(); fig.savefig(O+"/fig-marks.png",dpi=95); plt.close(fig)
fig,ax=plt.subplots(figsize=(13,3.9),facecolor="white"); ax.imshow(n[:45],interpolation="nearest",aspect="equal",extent=(-.5,199.5,44.5,-.5)); ax.set_xlabel("column"); ax.set_ylabel("row"); ax.set_title("The first 45 rows of FOND, brightness evened out",fontsize=13); fig.tight_layout(); fig.savefig(O+"/fig-top.png",dpi=110)
