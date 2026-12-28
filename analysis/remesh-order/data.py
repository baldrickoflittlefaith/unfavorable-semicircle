"""LOCUS's averaged groups on their grid. nice PYTHON -B analysis/remesh-order/data.py WORK FACES    FACES: locus-faces.npy written by analysis/slim-order/hands.py"""
import sys, numpy as np
if __name__=="__main__":
    W,F=sys.argv[1:]; f=np.load(F).astype(float); G=np.load("analysis/locus-grid/work/G.npy"); G/=np.linalg.norm(G,axis=1)[:,None]; u,_,v=np.linalg.svd(G); fr=u@v; print("hand of the grid's frame",round(np.linalg.det(fr),3))
    M=np.array([[1,0,0],[0,0,-1],[0,1,0.]])@fr; c=np.array([1,-1,1])*np.array([-97.69,120.39,-103.33])[[0,2,1]]        # first axis a, second -c, third b: analysis/point-order/cube.py
    print("axes of the rule (rows) in red, green, blue:\n",M.round(3),"\nhand",round(np.linalg.det(M),3)); ok=~np.isnan(f).any((1,2)); print(len(f),"groups; empty",(~ok).sum())
    P=((f@M.T)-(c-158.11/2)); np.savez(W+"/locus.npz",P=P.astype(np.float32),M=M,o=c-158.11/2); q=np.nanmean(P,1); print("places run",np.nanmin(q,0).round(1),np.nanmax(q,0).round(1))
