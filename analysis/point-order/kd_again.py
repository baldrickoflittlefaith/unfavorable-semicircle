import sys; sys.path.insert(0,"analysis/point-order")
from cube import *
for n in ("dual","locus-piece","fend-rest"):
    Q=load(n)@frame(n).T; P=Q[np.linspace(0,len(Q)-1,60000).astype(int)]; I=pairs(len(P)); print(n,"middle point, in turn",min((round(bad(kd(P*np.array(fl),o),I),4),nm(fl,o)) for fl,o in W48),"widest",min((round(bad(kd(P*np.array(fl)),I),4),fl) for fl in itertools.product((1,-1),repeat=3)))
