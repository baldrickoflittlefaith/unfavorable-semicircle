"""1l: for which orders (title at kt, letter at k) could a rule be seen at all?  If the rule were true, the true letter is drawn in proportion to its count, so the score would be sqrt(videos)*sd/mean.
Use: python3 -B title_letter_power.py LIBRARY VIDEOS > title_letter_power.txt"""
import sys,ctypes; sys.path.insert(0,"analysis/mnat-round3"); from net import *; K=60; A,B,_=coefs(K); P=np.ctypeslib.ndpointer; I8=P(np.int64); F8=P(np.float64); AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; g=np.random.default_rng(1)
tl=ctypes.CDLL(sys.argv[1]); tl.score.argtypes=[ctypes.c_int]*2+[I8]*4+[ctypes.c_int,ctypes.c_int64,F8,F8]
z=np.load("analysis/layout/tab.npz"); w=np.array([AL.find(c) if len(c)==1 else -1 for c in z["ch"]]); s=z["season"]; ok=(w>=0)&(z["num"]>=0)&(z["num"]<10**6)&(np.isin(s,(3,4,5,8,11,13,14,16))|((s==7)&(np.cumsum(s==7)>270))); j=np.sort(g.permutation(np.flatnonzero(ok))[:int(sys.argv[2])]); n,x=z["num"][j].astype(np.int64),w[j].astype(np.int64)
def sc(n,x,kt): T,V=np.zeros(K),np.zeros(K); tl.score(len(n),36,n,x,A,B,kt,pow(int(A[kt]),-1,M),T,V); Z=T/np.sqrt(V+1e-9); Z[kt]=0; return Z,np.sqrt(V/len(n))/(M/1e6/36)*np.sqrt(len(n))
R=[sc(n,x,k) for k in range(K)]; Z=np.array([r[0] for r in R]); E=np.array([r[1] for r in R]); np.fill_diagonal(E,0); o=E[~np.eye(K,dtype=bool)]
print(len(n),"videos; score expected if every video followed the order: 5%, 50%, 95% of 3,540 orders",np.round(np.quantile(o,[.05,.5,.95]),1),"; planted order of the first control (3rd, 8th):",round(float(E[2,7]),1))
for m in (8,12,20): print("  orders with an expected score of",m,"or more:",int((o>=m).sum()),"; highest real score among them",round(float(Z[E>=m].max()),1) if (E>=m).any() else "-")
u=[(k,int(np.argsort(E[k])[q])) for k,q in ((2,30),(10,45),(33,30),(50,50))]
for kt,k in u:
    for d in (1,2):
        a,b=n.copy(),x.copy()
        for q in range(0,len(a),d): r=run(int(g.integers(0,M)),K); a[q],b[q]=int(r[kt])*10**6//M,int(r[k])*36//M
        y=sc(a,b,kt)[0]; print("  planted title",kt+1,"letter",k+1,"in 1 of",d,": expected",round(float(E[kt,k])/d,1),"score there",round(float(y[k]),1),"; highest elsewhere",round(float(np.delete(y,k).max()),1))
