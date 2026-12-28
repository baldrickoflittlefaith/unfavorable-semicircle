import numpy as np
h=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3).astype(float)[:,np.arange(750)%15!=8]
p=h[2:330,:400]; s=p.max(2)-p.min(2)
for r in range(2,330,10): 
    x=np.flatnonzero((h[r,:420].max(1)-h[r,:420].min(1))>25); print(r,len(x),x[:3],x[-3:],h[r,40:52].astype(int).tolist()[:6])
