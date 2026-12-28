from est import *
KN={**{c:255. for c in (1,2,3)},**{c:0. for c in (4,5,6,7,10,11,14,15,18,19,27,31)},**{c:0. for c in range(32,68)}}
H=24; W=int(__import__("os").environ.get("W","10"))
def st(n): # symmetric taps about time n/R (n may be fractional)
    X=taps(n); return X[:,H:H+1]*1.0, X
def sfeat(n):
    X=taps(n); return np.c_[X[:,H],X[:,H+1:H+1+W]+X[:,H-1:H-1-W:-1]]
def fit(first,rows,r0=0,lam=.03,ret=False):
    T=(first+68*np.arange(r0,r0+rows)[:,None]+np.array(list(KN))[None]).astype(float); y=np.tile(np.array([KN[c] for c in KN]),rows); X=sfeat(T.ravel()); X1=np.c_[X,np.ones(len(X))]
    A=X1.T@X1; A[:-1,:-1]+=np.eye(W+1)*len(X)*lam**2; w=np.linalg.solve(A,X1.T@y); return w,(X1@w-y).std()
def read(w,first,rows,r0=0):
    T=(first+68*np.arange(r0,r0+rows)[:,None]+np.arange(68)[None]).astype(float); return (np.c_[sfeat(T.ravel()),np.ones(T.size)]@w).reshape(-1,68)
if __name__=="__main__":
    f0=int(np.load(S+"first.npy")); np.set_printoptions(linewidth=250); o=[]
    for d in np.arange(-9,-3,.25):
        w,s=fit(f0+d,300,200); o.append((round(s,2),d))
    print(o); d=min(o)[1]; w,s=fit(f0+d,300,200); v=read(w,f0+d,300,200); print("shift",d,"rms",s,"taps",np.round(w,0)); print(np.round(v.mean(0)).astype(int)); print(np.round(v.std(0)).astype(int)); print(np.round(v[100:112,:33]).astype(int))
