import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import turn; import numpy as np
z=np.load(o+"/colour.npz"); C,N=z["C"],z["N"]; m=(N[0]>1)&(N[5]>1); a,b=C[0][m],C[5][m]; f=turn(a,b); M=f(np.eye(3))-f(np.zeros((1,3))); ang=lambda M:np.degrees(np.arccos((np.trace(M)-1)/2)); rng=np.random.default_rng(0); h=np.arange(len(a))%2==0; g=turn(a[h],b[h]); boot=[]
for _ in range(500): i=rng.integers(0,len(a),len(a)); q=turn(a[i],b[i]); boot.append(ang(q(np.eye(3))-q(np.zeros((1,3)))))
print("corners seen undisturbed twice or more in rounds 1 and 6:",m.sum(),"| turn",ang(M).round(1),"degrees, 95%",np.quantile(boot,[.025,.975]).round(1),"| fitted on half, tested on half: correlation",np.corrcoef(g(a[~h]).ravel(),b[~h].ravel())[0,1].round(3),"distance left, median",np.median(np.linalg.norm(g(a[~h])-b[~h],axis=1)).round(1)); print("error of one such estimate: about 2 levels (controls.py)")
