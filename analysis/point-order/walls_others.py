"""walls.py's model on DUAL and FEND, no shift (exploring, no mark). Also each big box of FEND: are the last points in it on its middle planes?"""
import sys; sys.path.insert(0,"analysis/point-order")
from faces import *
exec(open("analysis/point-order/walls.py").read().split("Q={n:")[0].split("from faces import *")[1])
for n in ("dual","fend-rest"):
    c,s=CUBE[n]; V=orient((load(n)@frame(n).T-(np.array(c)-s/2))/s,*WAY[n]); g=np.linspace(0,len(V)-1,100000).astype(int); I=pairs(len(g))
    for D in (3,5): print(n,D,"halvings: plain %.4f, insides then walls %.4f"%(bad(morton(V[g],D),I),bad(wall(V[g]*2**D,D,.6/(s/2**D)),I)))
k=morton(V,1)
for o in range(4):
    X=V[k==o]; bits=np.array([o>>2&1,o>>1&1,o&1]); y=np.abs((X-.5-(bits-.5)/2)*s).min(1)<2; e=np.linspace(0,len(X),101).astype(int); print("fend box",o,"share within 2 levels of its planes: last hundredth %.2f, typical %.2f"%(y[e[-2]:].mean(),y.mean()))
