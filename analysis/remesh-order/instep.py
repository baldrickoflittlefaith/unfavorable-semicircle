"""D for the video controls: share of groups that stand on the next face of their own solid after the group before. The solid's faces are ranked by the rule, which real.py showed to be Blender's own list.  nice PYTHON -B analysis/remesh-order/instep.py WORK > analysis/remesh-order/instep.txt"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, rule; from solid import faces
W=sys.argv[1]; R=rule.remesh(7).reshape(-1)
for s in ("dense-SMOOTH","v-dense-SMOOTH","v-coral-SMOOTH","v-dense-SMOOTH-loose","locus-cut","locus"):
    Z=np.load(f"{W}/solid-{s}.npz"); r=np.sort(R[faces(Z["S"]).reshape(-1)>0]); e=Z["e"]; k=np.where(e>=0,R[e.clip(0)],-1); p=np.searchsorted(r,k).clip(0,len(r)-1); on=(k>=0)&(r[p]==k); print("%-22s on a face %.4f | next group on the next face %.4f | faces per group %.3f"%(s,on.mean(),(on[1:]&on[:-1]&(np.diff(p)==1)).mean(),len(r)/len(e)))
