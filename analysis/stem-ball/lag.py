"""The video falls short after a jump. Shortfall by size of the jump and by corner, measured on the seven discs, whose true places are known (short.txt). import only."""
import numpy as np
JUMP=np.array([0,.3,.55,.85,1.25,1.75,2.5,3.5,5,7.5,12,30])
SHORT=np.array([[0,.04,.08,.11,.18,.5,.83,1.13,1.13,1.11,.96,.72],[0,.04,.18,.25,.29,.48,.72,1.2,1.14,.83,.94,.86],[0,.05,.11,.27,.35,.4,.76,1.05,.76,.59,.55,.3],[0,.02,.06,.08,.2,.4,.63,.89,.77,.76,.54,.3]])
def mend(X):
    """X (view, face, corner, 3): the shift is worked out from the average of the views and is the same for all of them"""
    P=X.mean(0); T=P.copy()
    for f in range(1,P.shape[0]):
        J=P[f]-T[f-1,3]; j=np.linalg.norm(J,axis=1)+1e-9
        for _ in range(2): s=np.array([np.interp(j[t],JUMP,SHORT[t]) for t in range(4)]); j2=np.linalg.norm(P[f]-T[f-1,3],axis=1)+s; j=j2
        T[f]=P[f]+J/np.linalg.norm(J,axis=1,keepdims=True).clip(1e-9)*s[:,None]
    return X+(T-P)
