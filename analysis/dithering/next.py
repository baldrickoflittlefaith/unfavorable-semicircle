"How far are neighbours from independent? Correlation of residues, with standard error."
from neigh import *
for k in ("GOLDEN BL","GOLDEN BR","GOLDEN strip","HARVEST bottom","HARVEST TL even"):
    m=dots(P[k])[...,3];s=np.clip(smooth(m[...,None],4.)[...,0],0,1);ok=(s>.03)&(s<.97);z=np.where(ok,(m-s)/np.sqrt(np.maximum(s*(1-s),1e-3)),0);o=[]
    if k!="GOLDEN BL" and "HARVEST" not in k: z=z[::2]
    for dy,dx in ((0,1),(0,2),(0,3),(1,0),(2,0),(1,1),(1,-1)):
        h,w=z.shape;u=z[:h-dy,max(0,-dx):w-max(0,dx)];v=z[dy:,max(0,dx):w-max(0,-dx)];n=(u*v!=0).sum();o.append("%d,%d: %+.3f"%(dy,dx,(u*v).sum()/n))
    print(k,"down,across |"," ".join(o),"| standard error %.3f"%(1/np.sqrt(n)))
