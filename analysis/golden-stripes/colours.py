"Step 1: the exact stripe colours.   python -B analysis/golden-stripes/colours.py PICS.npz"
import numpy as np, sys
from collections import Counter
Z=np.load(sys.argv[1])
def cnt(a,n): return Counter(map(tuple,a.reshape(-1,3).tolist())).most_common(n)
for k in ("GOLDEN-2022","GOLDEN"):
    G=Z[k]
    for n,y0,y1,x0,x1 in (("top right stripes",173,376,387,769),("top right above",1,173,387,769),("top left",1,376,1,384),("bottom left",387,674,1,384),("bottom right",387,674,387,769),("strip",677,769,1,769)):
        q=G[y0:y1:2,x0:x1:2]; c=cnt(q,16); print(k,"|",n,"| places",q.shape[0]*q.shape[1],"| colours",len(set(map(tuple,q.reshape(-1,3).tolist()))),"|",c)
G=Z["GOLDEN-2022"]; q=cnt(G,60); print("whole picture:",q)
for n,p in (("rest of top right, rows 173-375",G[172:376:2,386:769]),("odd rows, even columns",G[173:376:2,386:769:2])): print(n,cnt(p,16))
