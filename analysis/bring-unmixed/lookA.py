"""Half A only: the six steps of a pixel against those of the pixels one, two and three turns away   -> lookA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
O,_=orbits(lay(rgb())); O=O[halves(len(O))]; S=step(O); print(O.shape)
np.set_printoptions(linewidth=200,suppress=True,precision=2)
a=np.concatenate([np.roll(S,-j,1) for j in range(4)])   # every pixel as first
for t,n in ((1,"rot90"),(2,"half"),(3,"rot270")):
    for i in range(3):
        H=np.zeros((6,6)); np.add.at(H,(a[:,0,i],a[:,t,i]),1); print(n,"RGB"[i],"rows X, columns turned; share of row:"); print(np.c_[H/H.sum(1)[:,None],H.sum(1)])
