"""lean.py : the lead's own check of season 17's new layout (season-17.csv) against the older one, without the first program's code.
Said beforehand. In the well-settled part (videos from 2,600 on) each held pixel is compared with the held pixel k columns beside the one directly above, k = -6 to 6: mean colour difference over that of random pairs.
If a layout is upright, k = 0 is the smallest and both sides rise alike. If rows creep by a steady amount, the smallest lies elsewhere. Then the same for pixels 5 rows apart (a creep of 0.6 a row would show as 3).
Lines are read as continuous, so the place of the cut does not matter."""
import csv,numpy as np,sys
R=list(csv.DictReader(open("analysis/straighten/season-17.csv"))); held=[r for r in R if r["youtube_id"]]; W=101
c=np.array([[int(r["colour"][i:i+2],16) for i in (0,2,4)] for r in held],float); p=np.array([int(r["position"]) for r in held]); print("videos",len(p),"places",p.max()-p.min()+1)
old=np.load("analysis/layout/kept/s17_W100.npz"); print("older layout holds",old.files)
rng=np.random.default_rng(1)
def look(p,c,W,name,first=2600):
    i=np.argsort(p); p,c=p[i],c[i]; g=np.full((p.max()+W*12,3),np.nan); g[p]=c; s=p[first:]; base=np.abs(c[first:]-c[first:][rng.permutation(len(s))]).sum(1).mean()
    for d in (1,2,5,10):
        o=[]
        for k in range(-8,9):
            q=s-d*W+k; ok=q>=p[first]; e=np.abs(g[s[ok]]-g[q[ok]]).sum(1); o.append(np.nanmean(e)/base)
        o=np.array(o); print(f"{name}, {d:2} rows up: smallest at k = {o.argmin()-8:+d} ({o.min():.3f}) | "+" ".join(f"{v:.2f}" for v in o),flush=True)
look(p,c,W,"new, 101")
import glob
g0=old["g0"].astype(int); key=[k for k in old.files if old[k].ndim==2 and old[k].shape[-1]==3]
sys.path.insert(0,"analysis/straighten"); from st import season
xf,tf,nf=season(17,"file"); po=np.arange(len(xf))+(g0 if g0.max()>50 and (np.diff(g0)>=0).all() else np.cumsum(g0)); look(po,np.asarray(xf,float),100,"older, 100")
