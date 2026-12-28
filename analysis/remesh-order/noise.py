"""How far LOCUS's averaged corners can be trusted: half the difference of two averages of four copies. nice PYTHON -B analysis/remesh-order/noise.py WORK > analysis/remesh-order/noise.txt"""
import sys; W=sys.argv[1]; sys.path[:0]=["analysis/slim-order"]
from locus import *
G=[np.concatenate([groups(raw(f"series/locus-{2*k+e}"),1) for e in (0,1)]) for k in range(8)]; S=back(G); del G; M=np.load(W+"/locus.npz")["M"]
for k in (1,2,4,7): S[k]=S[k][:,[0,4,2,3,1,5]]                 # mirrored copies go round the other way (analysis/slim-order/hands.py)
C=np.stack([S[:,:,0],S[:,:,1],S[:,:,2:4].mean(2),S[:,:,4]],2)@M.T
for nm,A in (("copies 1 4 6 7 against 2 3 5 8 (other hand)",([0,3,5,6],[1,2,4,7])),("copies 1 2 3 4 against 5 6 7 8",([0,1,2,3],[4,5,6,7])),("copies 1 2 5 6 against 3 4 7 8",([0,1,4,5],[2,3,6,7]))):
    d=(np.nanmean(C[A[0]],0)-np.nanmean(C[A[1]],0))/2; ok=~np.isnan(d).any((1,2)); d=d[ok]; m=d.mean(1); e=d-m[:,None]
    cut=lambda x:x[np.linalg.norm(x,axis=1)<np.quantile(np.linalg.norm(x,axis=1),.99)]; print(nm,"\n   middle of a group: spread along the three axes",cut(m).std(0).round(3),"length",round(float((cut(m)**2).sum(1).mean()**.5),3),"| a corner less the middle:",e.reshape(-1,3).std(0).round(3),"| link to the group before",[round(float(np.corrcoef(m[:-1,a],m[1:,a])[0,1]),2) for a in range(3)],flush=True); 
    if A[0][1]==3: np.savez(W+"/noise.npz",mid=np.cov(cut(m).T),cor=np.cov(e.reshape(-1,3).T)*4/3)
