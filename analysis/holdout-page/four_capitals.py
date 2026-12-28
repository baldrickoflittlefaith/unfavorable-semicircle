"""Which letters fit the noises B, S, H and F by their place in the cut alone?   python -B four_capitals.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz   (from the project folder)
These four were named from the known poem. The cut (length of a noise and its start) is fitted here WITHOUT them, on the other 29 letters; then every letter is tried for each. Written after one_cut.py was seen; no mark."""
import sys,io,contextlib,numpy as np
src=open("analysis/holdout-page/one_cut.py").read().split("g0 = np.random")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
four="BSHF"; rest=[k for k in raw if k not in four+" "]; best=(9,)
for ff in np.arange(.1,.25,.001):
    for qq in np.arange(0,1,.05):
        w=np.array([wrap(raw[k]+np.floor(AL.index(k)*(44106+ff)+qq)-raw["e"],P) for k in rest]); mm=np.median(w); v=np.sqrt(np.mean(np.clip(w-mm,-1.5,1.5)**2)); best=min(best,(v,ff,qq,mm))
print("best typical miss without the four: %.3f at 44,106 + %.3f"%(best[0],best[1]))
# several cuts fit the 29 letters equally well, because every start is rounded to a whole sample; all of them within 0.02 of the best are used
use=[]
for ff in np.arange(.1,.25,.0005):
    for qq in np.arange(0,1,.025):
        w=np.array([wrap(raw[k]+np.floor(AL.index(k)*(44106+ff)+qq)-raw["e"],P) for k in rest]); mm=np.median(w); v=np.sqrt(np.mean(np.clip(w-mm,-1.5,1.5)**2))
        if v<best[0]+.02: use.append((ff,qq,mm))
print("equally good cuts: %d, length 44,106 + %.4f to %.4f"%(len(use),min(u[0] for u in use),max(u[0] for u in use)))
for k in four+"eT":
    n={}
    for ff,qq,mm in use:
        for i in range(52):
            if abs(wrap(raw[k]+np.floor(i*(44106+ff)+qq)-raw["e"]-mm,P))<.3: n[AL[i]]=n.get(AL[i],0)+1
    print("%s: fits as "%k+", ".join("%s in %d%% of the cuts%s"%(a,round(100*c/len(use)),"" if a==k or a not in raw or a in four else " (has another noise)") for a,c in sorted(n.items(),key=lambda x:-x[1])))
