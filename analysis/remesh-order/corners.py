"""C: which of the eight ways round, and from which corner, are the faces listed on each axis?  nice PYTHON -B analysis/remesh-order/corners.py WORK > analysis/remesh-order/corners.txt"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, fit, rule
W=sys.argv[1]; NODE=np.array([[[0,-1,-1],[0,-1,0],[0,0,-1],[0,0,0]],[[-1,0,-1],[0,0,-1],[-1,0,0],[0,0,0]],[[-1,-1,0],[-1,0,0],[0,-1,0],[0,0,0]]])     # the four boxes round an edge, numbered as in the source
LIST=np.array([[2,3,1,0],[0,1,3,2]])                                 # first end inside; second end inside. The source's lists, each reversed by MOD_remesh.c when the face is written
if __name__=="__main__":
    ways=[tuple(np.roll(LIST[k],-j)) for k in (0,1) for j in range(4)]; print("lists of the four boxes, corner 1 first; the rule allows the first and the fifth:",[tuple(map(int,w)) for w in ways])
    for s in sys.argv[2:]:
        X=fit.load(W,s); Z=np.load(f"{W}/{s}-7-remesh.npz"); p,e=Z["p"],Z["e"]; ok=e>=0; d=e[ok]//128**3; c=((X-X.mean(1,keepdims=True))@fit.turn(p[4:7]/79.))[ok]; c=c/fit.H
        for k in range(3):
            q=d==k; T=np.stack([NODE[k][list(w)]+.5-.5*np.eye(3)[k] for w in ways]); sc=np.einsum("ija,wja->iw",c[q],T); n=np.bincount(sc.argmax(1),minlength=8)/q.sum()
            print("%-13s axis %d, %6d faces: share of each list"%(s,k+1,q.sum()),n.round(3),"| allowed two %.3f"%(n[0]+n[4]),"| two commonest are the allowed:",set(np.argsort(-n)[:2])=={0,4})
