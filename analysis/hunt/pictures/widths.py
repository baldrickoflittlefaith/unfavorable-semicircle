# neighbour similarity per lag: corr of colour(i) with colour(i+w), for unnamed seasons (upload order) + BRILL
import numpy as np
from PIL import Image
D='/tmp/work/hunt/pictures/'
T=np.load(D+'tab.npz');rgb=T['rgb'];se=T['season']
for s in [1,2,3,4,5,6,7,8,9,10,11,13,14,16,17,99]:
    X=rgb[se==s];X=X-X.mean(0);n=len(X);v=(X**2).sum(1).mean()
    if s==99: X=X
    L=min(400,n//4)
    c=np.array([0]+[(X[:-w]*X[w:]).sum(1).mean()/v for w in range(1,L)])
    c2=c.copy();o=np.argsort(-c[8:])[:6]+8
    print(s,n,'lag1 %.2f lag2 %.2f'%(c[1],c[2]),'best',[(int(w),round(float(c[w]),2)) for w in o],'median',round(float(np.median(c[8:])),2))
