"""Red in C. python3 -B red.py FORM2.npy TMP     (needs W_*.pkl from colour2.py)"""
from colour2 import *
C=np.asarray(x[EC-47*131072-64:EC+64],float); it=[]; M={}
for al in ("FFFF00","FF0000"):
    W=pickle.load(open(T+"/W_%s.pkl"%al,"rb"))
    for j in (13,14,15,16): P=read(C[64:],47,W,j)[...,0]; M[al,j]=P.mean(0); a8=lambda v:v.reshape(8,8,16,8).mean((1,3)); print(al,"place",j%16,"odd against even: areas %.3f"%r(a8(P[::2].mean(0)),a8(P[1::2].mean(0))),"next block %.3f"%r(P.mean(0)[:,1:],P.mean(0)[:,:-1])); it.append((al+" place %d"%(j%16),g(np.roll(P.mean(0),(1,-48),(0,1)),(5,5))))
k=list(M); print(np.array([[r(a8(M[a]),a8(M[b])) for a in k] for b in k])); sheet(it,4,T+"/red.png")
