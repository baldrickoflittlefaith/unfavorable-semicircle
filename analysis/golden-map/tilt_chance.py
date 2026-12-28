"The marks of the slanted view. usage: tilt_chance.py (reads tilt-windows.txt and europe-tilt.json beside it)"
import json, numpy as np
A="analysis/golden-map/"; e=json.load(open(A+"europe-tilt.json")); r=[l.split() for l in open(A+"tilt-windows.txt") if l.split()[0] in ("invented","earth")]; v=np.array([[e["whole"],e["held"]]]+[[float(a),float(b)] for _,a,b in r]); k=np.array([a=="earth" for a,_,_ in r])
z=(v-np.median(v,0))/np.median(abs(v-np.median(v,0)),0); S=z.sum(1); print("windows",len(r),"| Europe whole %.3f held out %.3f score S %.2f"%(*v[0],S[0]))
for n,m in (("invented",~k),("real Earth elsewhere",k),("both",k|True)):
    q=v[1:][m]; print(f"{n} ({m.sum()}): whole median {np.median(q[:,0]):.3f} highest {q[:,0].max():.3f}, as good {np.mean(q[:,0]>=v[0,0]):.1%}; held out median {np.median(q[:,1]):.3f} highest {q[:,1].max():.3f}, as good {np.mean(q[:,1]>=v[0,1]):.1%}; S as good {np.sum(S[1:][m]>=S[0])}, p = {(1+np.sum(S[1:][m]>=S[0]))/(1+m.sum()):.3f}")
