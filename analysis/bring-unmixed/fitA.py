"""Half A: weights by grid, share explained, names   -> fitA.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from method import *
O,_=orbits(lay(np.clip(rgb(),0,255))); a=all4(O[halves(len(O))]); X=a[:,0]
print("names: all",call(a),"R G B",[call(a,i) for i in range(3)]); print([[tuple(np.round(q,3)) for q in rates(a[:,0,i],a[:,1,i])] for i in range(3)])
g=np.ptp(X,axis=1)<30; f=lambda wg,wc,t=1,tol=25:(explained(X,a[:,t],wg,wc,tol)[1]>=0).sum()
grid=[(f(wg,wc,1,15),round(wg,2),round(wc,2)) for wg in np.arange(.6,1,.03) for wc in np.arange(.2,1,.03)]; print("best weights (hits within 15, w grey, w coloured)",sorted(grid)[::-1][:5]); m=max(grid)
mid,_=explained(X,a[:,1],.81,.42); print("pixels with a middle step",mid.sum()); [print("turn",t,"explained %.3f"%(f(.81,.42,t)/mid.sum()),"one weight .81 for all: %.3f"%(f(.81,.81,t)/mid.sum())) for t in (1,2,3)]
